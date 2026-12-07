from django.contrib import messages
from django.db.models import Sum
from django.db.models.deletion import ProtectedError
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BrandForm, CategoryForm, ProductForm
from .models import Brand, Category, Product


# ---------------------------------------------------------------- Dashboard
def dashboard(request):
    context = {
        'total_products': Product.objects.count(),
        'total_categories': Category.objects.count(),
        'total_brands': Brand.objects.count(),
        'total_stock': Product.objects.aggregate(total=Sum('stock_quantity'))['total'] or 0,
        'recent_products': Product.objects.select_related('brand', 'category')[:5],
    }
    return render(request, 'inventory/dashboard.html', context)


# ----------------------------------------------------------------- Products
def product_list(request):
    products = Product.objects.select_related('brand', 'category')
    query = request.GET.get('q', '').strip()
    if query:
        products = products.filter(product_name__icontains=query)
    return render(request, 'inventory/product_list.html', {'products': products, 'query': query})


def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Product "{product.product_name}" was added successfully.')
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'inventory/product_form.html', {'form': form, 'title': 'Add Product'})


def product_detail(request, pk):
    product = get_object_or_404(Product.objects.select_related('brand', 'category'), pk=pk)
    return render(request, 'inventory/product_detail.html', {'product': product})


def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, f'Product "{product.product_name}" was updated successfully.')
            return redirect('product_detail', pk=product.pk)
    else:
        form = ProductForm(instance=product)
    return render(request, 'inventory/product_form.html',
                  {'form': form, 'title': 'Edit Product', 'product': product})


def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        name = product.product_name
        product.delete()
        messages.success(request, f'Product "{name}" was deleted.')
        return redirect('product_list')
    return render(request, 'inventory/confirm_delete.html', {
        'object_type': 'product', 'object_name': product.product_name,
        'cancel_url': 'product_list',
    })


# --------------------------------------------------------------- Categories
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'inventory/category_list.html', {'categories': categories})


def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save()
            messages.success(request, f'Category "{category.category_name}" was added successfully.')
            return redirect('category_list')
    else:
        form = CategoryForm()
    return render(request, 'inventory/simple_form.html',
                  {'form': form, 'title': 'Add Category', 'cancel_url': 'category_list'})


def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, f'Category "{category.category_name}" was updated successfully.')
            return redirect('category_list')
    else:
        form = CategoryForm(instance=category)
    return render(request, 'inventory/simple_form.html',
                  {'form': form, 'title': 'Edit Category', 'cancel_url': 'category_list'})


def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        name = category.category_name
        try:
            category.delete()
            messages.success(request, f'Category "{name}" was deleted.')
        except ProtectedError:
            messages.error(request, f'Cannot delete "{name}" because products still use it.')
        return redirect('category_list')
    return render(request, 'inventory/confirm_delete.html', {
        'object_type': 'category', 'object_name': category.category_name,
        'cancel_url': 'category_list',
    })


# ------------------------------------------------------------------- Brands
def brand_list(request):
    brands = Brand.objects.all()
    return render(request, 'inventory/brand_list.html', {'brands': brands})


def brand_create(request):
    if request.method == 'POST':
        form = BrandForm(request.POST)
        if form.is_valid():
            brand = form.save()
            messages.success(request, f'Brand "{brand.brand_name}" was added successfully.')
            return redirect('brand_list')
    else:
        form = BrandForm()
    return render(request, 'inventory/simple_form.html',
                  {'form': form, 'title': 'Add Brand', 'cancel_url': 'brand_list'})


def brand_update(request, pk):
    brand = get_object_or_404(Brand, pk=pk)
    if request.method == 'POST':
        form = BrandForm(request.POST, instance=brand)
        if form.is_valid():
            form.save()
            messages.success(request, f'Brand "{brand.brand_name}" was updated successfully.')
            return redirect('brand_list')
    else:
        form = BrandForm(instance=brand)
    return render(request, 'inventory/simple_form.html',
                  {'form': form, 'title': 'Edit Brand', 'cancel_url': 'brand_list'})


def brand_delete(request, pk):
    brand = get_object_or_404(Brand, pk=pk)
    if request.method == 'POST':
        name = brand.brand_name
        try:
            brand.delete()
            messages.success(request, f'Brand "{name}" was deleted.')
        except ProtectedError:
            messages.error(request, f'Cannot delete "{name}" because products still use it.')
        return redirect('brand_list')
    return render(request, 'inventory/confirm_delete.html', {
        'object_type': 'brand', 'object_name': brand.brand_name,
        'cancel_url': 'brand_list',
    })
