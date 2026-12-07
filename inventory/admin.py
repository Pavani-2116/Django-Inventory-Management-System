from django.contrib import admin

from .models import Brand, Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('category_name', 'created_at')
    search_fields = ('category_name',)


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('brand_name', 'created_at')
    search_fields = ('brand_name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('product_name', 'brand', 'category', 'price', 'stock_quantity', 'created_at')
    list_filter = ('brand', 'category')
    search_fields = ('product_name',)
