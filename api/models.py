import uuid

from django.db import models
from django.utils.html import format_html
from django.utils.text import slugify


# Create your models here.
class Category(models.Model):
    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=100)
    # image = models.ImageField(upload_to="category_images/")
    image = models.URLField(verbose_name="Imagen")
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name="Fecha de creación"
    )
    updated_at = models.DateTimeField(
        auto_now=True, verbose_name="Fecha de actualización"
    )
    is_active = models.BooleanField(default=True, verbose_name="Activo")

    def __str__(self):
        return self.title

    def mostrar_imagen(self):
        return format_html(f"<img src='{self.image}' width='100' height='100' />")


class Product(models.Model):
    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=100, verbose_name="Nombre del producto")
    slug = models.SlugField(
        max_length=100,
        unique=True,
        verbose_name="Slug",
        null=True,
        blank=True,
        editable=False,
    )

    description = models.TextField(verbose_name="Descripción del producto")
    fake_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Precio falso",
        null=True,
        blank=True,
        help_text="No es necesario pasarle un precio falso",
    )
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio")
    # image = models.ImageField(
    #     upload_to="product_images/", verbose_name="Imagen del producto"
    # )
    image = models.URLField(verbose_name="Imagen")
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        verbose_name="Categoría",
    )
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name="Fecha de creación"
    )
    updated_at = models.DateTimeField(
        auto_now=True, verbose_name="Fecha de actualización"
    )
    is_active = models.BooleanField(default=True, verbose_name="Activo")

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        return super().save()

    def mostrar_imagen(self):
        return format_html(f"<img src='{self.image}' width='100' height='100' />")
