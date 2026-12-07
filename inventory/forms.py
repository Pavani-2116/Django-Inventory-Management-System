from django import forms

from .models import Brand, Category, Product


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['category_name', 'description']
        labels = {'category_name': 'Category Name', 'description': 'Description'}
        widgets = {
            'category_name': forms.TextInput(attrs={'placeholder': 'e.g. Electronics'}),
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Short description (optional)'}),
        }

    def clean_category_name(self):
        name = self.cleaned_data['category_name'].strip()
        if not name:
            raise forms.ValidationError('Category name is required.')
        duplicates = Category.objects.filter(category_name__iexact=name)
        if self.instance.pk:
            duplicates = duplicates.exclude(pk=self.instance.pk)
        if duplicates.exists():
            raise forms.ValidationError('A category with this name already exists.')
        return name


class BrandForm(forms.ModelForm):
    class Meta:
        model = Brand
        fields = ['brand_name', 'description']
        labels = {'brand_name': 'Brand Name', 'description': 'Description'}
        widgets = {
            'brand_name': forms.TextInput(attrs={'placeholder': 'e.g. Samsung'}),
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Short description (optional)'}),
        }

    def clean_brand_name(self):
        name = self.cleaned_data['brand_name'].strip()
        if not name:
            raise forms.ValidationError('Brand name is required.')
        duplicates = Brand.objects.filter(brand_name__iexact=name)
        if self.instance.pk:
            duplicates = duplicates.exclude(pk=self.instance.pk)
        if duplicates.exists():
            raise forms.ValidationError('A brand with this name already exists.')
        return name


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['product_name', 'description', 'price', 'brand', 'category',
                  'stock_quantity', 'image']
        labels = {
            'product_name': 'Product Name',
            'description': 'Description',
            'price': 'Price',
            'brand': 'Brand',
            'category': 'Category',
            'stock_quantity': 'Stock Quantity',
            'image': 'Product Image',
        }
        error_messages = {
            'stock_quantity': {'min_value': 'Stock quantity cannot be negative.'},
        }
        widgets = {
            'product_name': forms.TextInput(attrs={'placeholder': 'e.g. Wireless Mouse'}),
            'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Describe the product'}),
            'price': forms.NumberInput(attrs={'placeholder': '0.00', 'step': '0.01'}),
            'stock_quantity': forms.NumberInput(attrs={'placeholder': '0'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['brand'].empty_label = '-- Select brand --'
        self.fields['category'].empty_label = '-- Select category --'
        # Bootstrap styling
        for name, field in self.fields.items():
            css = 'form-select' if name in ('brand', 'category') else 'form-control'
            field.widget.attrs['class'] = css

    def clean_product_name(self):
        name = self.cleaned_data['product_name'].strip()
        if not name:
            raise forms.ValidationError('Product name is required.')
        return name

    def clean_price(self):
        price = self.cleaned_data['price']
        if price is None or price <= 0:
            raise forms.ValidationError('Price must be greater than zero.')
        return price

    def clean_stock_quantity(self):
        qty = self.cleaned_data['stock_quantity']
        if qty is None or qty < 0:
            raise forms.ValidationError('Stock quantity cannot be negative.')
        return qty


# Add Bootstrap classes to Category/Brand forms too
for _form in (CategoryForm, BrandForm):
    for _f in _form.base_fields.values():
        _f.widget.attrs['class'] = 'form-control'
