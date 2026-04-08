from django.contrib import admin

from api.models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("title", "mostrar_imagen", "is_active", "created_at", "updated_at")
    list_filter = ("is_active", "created_at")
    search_fields = ("title",)
    readonly_fields = ("id", "mostrar_imagen", "created_at", "updated_at")
    fields = (
        "id",
        "title",
        "image",
        "mostrar_imagen",
        "is_active",
        "created_at",
        "updated_at",
    )


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "mostrar_imagen",
        "slug",
        "price",
        "fake_price",
        "category",
        "is_active",
        "created_at",
        "updated_at",
    )
    list_filter = ("is_active", "category", "created_at", "updated_at")
    search_fields = ("title", "slug", "description")
