from django.contrib import admin
from .models import Category, Product, CartItem, Order

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'battery_capacity', 'year')
    search_fields = ('name',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'price', 'created')
    list_filter = ('category',)
    search_fields = ('name',)
    list_select_related = ('category',)

@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'product', 'quantity', 'total_price')
    list_filter = ('user',)
    search_fields = ('product__name', 'user__username')

    def total_price(self, obj):
        return obj.total_price()
    total_price.short_description = 'Total Price'

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'created', 'completed', 'total')
    list_filter = ('completed', 'created')
    search_fields = ('user__username',)
    filter_horizontal = ('items',)

    def total(self, obj):
        return obj.total()
    total.short_description = 'Total Price'
