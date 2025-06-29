from django import forms
from django.forms import inlineformset_factory
from .models import Product, Tag, Image

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'category', 'price', 'count', 'date', 'title',
            'description', 'full_description',
            'free_delivery', 'rating'
        ]
        widgets = {
            'date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

class TagForm(forms.ModelForm):
    class Meta:
        model = Tag
        fields = ['name']

class ImageForm(forms.ModelForm):
    class Meta:
        model = Image
        fields = ['src', 'alt']

TagFormSet = inlineformset_factory(Product, Tag, form=TagForm, extra=1, can_delete=True)
ImageFormSet = inlineformset_factory(Product, Image, form=ImageForm, extra=1, can_delete=True)