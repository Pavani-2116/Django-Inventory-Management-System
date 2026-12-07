import shutil
import tempfile
from io import BytesIO

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from .models import Brand, Category, Product

TEMP_MEDIA = tempfile.mkdtemp()


def make_image():
    buf = BytesIO()
    Image.new('RGB', (10, 10), 'red').save(buf, 'PNG')
    return SimpleUploadedFile('t.png', buf.getvalue(), content_type='image/png')


@override_settings(MEDIA_ROOT=TEMP_MEDIA)
class InventoryTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(TEMP_MEDIA, ignore_errors=True)
        super().tearDownClass()

    def setUp(self):
        self.cat = Category.objects.create(category_name='Electronics')
        self.brand = Brand.objects.create(brand_name='Sony')
        self.product = Product.objects.create(
            product_name='Headphones', description='Nice', price='99.99',
            brand=self.brand, category=self.cat, stock_quantity=5)

    def product_data(self, **kw):
        data = {'product_name': 'Mouse', 'description': 'Wireless', 'price': '10.50',
                'brand': self.brand.pk, 'category': self.cat.pk, 'stock_quantity': 3}
        data.update(kw)
        return data

    def test_all_get_pages_load(self):
        names = [('dashboard', []), ('product_list', []), ('product_create', []),
                 ('product_detail', [self.product.pk]), ('product_update', [self.product.pk]),
                 ('product_delete', [self.product.pk]), ('category_list', []), ('category_create', []),
                 ('category_update', [self.cat.pk]), ('category_delete', [self.cat.pk]),
                 ('brand_list', []), ('brand_create', []), ('brand_update', [self.brand.pk]),
                 ('brand_delete', [self.brand.pk])]
        for name, args in names:
            r = self.client.get(reverse(name, args=args))
            self.assertEqual(r.status_code, 200, name)

    def test_dashboard_counts(self):
        r = self.client.get(reverse('dashboard'))
        self.assertEqual(r.context['total_products'], 1)
        self.assertEqual(r.context['total_stock'], 5)

    def test_product_create_with_image(self):
        r = self.client.post(reverse('product_create'), self.product_data(image=make_image()))
        self.assertRedirects(r, reverse('product_list'))
        p = Product.objects.get(product_name='Mouse')
        self.assertTrue(p.image.name.startswith('products/'))

    def test_product_validation(self):
        r = self.client.post(reverse('product_create'), self.product_data(price='0', stock_quantity=-1, product_name='Keep me'))
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'Price must be greater than zero.')
        self.assertContains(r, 'Stock quantity cannot be negative.')
        self.assertContains(r, 'Keep me')  # values preserved
        self.assertEqual(Product.objects.count(), 1)

    def test_product_update_and_delete_post_only(self):
        url = reverse('product_update', args=[self.product.pk])
        r = self.client.post(url, self.product_data(product_name='Renamed'))
        self.assertRedirects(r, reverse('product_detail', args=[self.product.pk]))
        self.product.refresh_from_db()
        self.assertEqual(self.product.product_name, 'Renamed')
        durl = reverse('product_delete', args=[self.product.pk])
        self.client.get(durl)
        self.assertEqual(Product.objects.count(), 1)  # GET does not delete
        self.client.post(durl)
        self.assertEqual(Product.objects.count(), 0)

    def test_invalid_id_404(self):
        self.assertEqual(self.client.get(reverse('product_detail', args=[9999])).status_code, 404)

    def test_duplicate_category_and_brand(self):
        r = self.client.post(reverse('category_create'), {'category_name': 'electronics', 'description': ''})
        self.assertContains(r, 'already exists')
        r = self.client.post(reverse('brand_create'), {'brand_name': 'SONY', 'description': ''})
        self.assertContains(r, 'already exists')

    def test_category_brand_crud(self):
        self.client.post(reverse('category_create'), {'category_name': 'Toys', 'description': 'x'})
        c = Category.objects.get(category_name='Toys')
        self.client.post(reverse('category_update', args=[c.pk]), {'category_name': 'Games', 'description': ''})
        c.refresh_from_db(); self.assertEqual(c.category_name, 'Games')
        # editing keeping same name must not trigger duplicate error
        r = self.client.post(reverse('category_update', args=[c.pk]), {'category_name': 'Games', 'description': 'y'})
        self.assertEqual(r.status_code, 302)
        self.client.post(reverse('category_delete', args=[c.pk]))
        self.assertFalse(Category.objects.filter(pk=c.pk).exists())
        self.client.post(reverse('brand_create'), {'brand_name': 'LG', 'description': ''})
        b = Brand.objects.get(brand_name='LG')
        self.client.post(reverse('brand_delete', args=[b.pk]))
        self.assertFalse(Brand.objects.filter(pk=b.pk).exists())

    def test_protected_delete(self):
        r = self.client.post(reverse('category_delete', args=[self.cat.pk]), follow=True)
        self.assertTrue(Category.objects.filter(pk=self.cat.pk).exists())
        self.assertContains(r, 'Cannot delete')
        r = self.client.post(reverse('brand_delete', args=[self.brand.pk]), follow=True)
        self.assertTrue(Brand.objects.filter(pk=self.brand.pk).exists())

    def test_search(self):
        r = self.client.get(reverse('product_list'), {'q': 'zzz'})
        self.assertNotContains(r, 'Headphones')
