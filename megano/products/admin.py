from django.contrib import admin
from .models import Product, Image, Tag, Specification, Review
# Register your models here.

class ImageInline(admin.TabularInline):
    model = Image
    extra = 1

class SpecificationInline(admin.TabularInline):
    model = Specification
    extra = 1

class ReviewInline(admin.TabularInline):
    model = Review
    extra = 1

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'category', 'free_delivery', 'rating','is_banner')
    search_fields = ('title', 'description')
    list_filter = ('category', 'free_delivery', 'rating')
    inlines = [ImageInline,SpecificationInline, ReviewInline]
