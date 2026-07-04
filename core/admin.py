from django.contrib import admin
from .models import Product, Order, OrderItem


# ---------------- ORDER ITEMS ----------------
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product_name", "price", "qty", "subtotal")


# ---------------- PRODUCT ----------------
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "price",
        "size",
        "color",
        "created_at",
    )

    search_fields = ("name",)
    list_filter = ("size", "color")


# ---------------- ORDER ----------------
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "phone",
        "payment_method",
        "total",
        "status",
        "created_at",
    )

    list_filter = (
        "status",
        "payment_method",
        "created_at",
    )

    search_fields = (
        "name",
        "phone",
        "address",
    )

    readonly_fields = (
        "created_at",
    )

    inlines = [OrderItemInline]


# ---------------- ORDER ITEM ----------------
@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):

    list_display = (
        "order",
        "product_name",
        "price",
        "qty",
        "subtotal",
    )

    search_fields = (
        "product_name",
    )