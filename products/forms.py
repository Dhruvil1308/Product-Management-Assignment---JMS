from django import forms

from .models import Product


class MultiImageInput(forms.ClearableFileInput):
    allow_multiple_selected = True


class ProductForm(forms.ModelForm):
    extra_images = forms.ImageField(
        required=False,
        widget=MultiImageInput(attrs={'multiple': True}),
        help_text="Upload one or more gallery images. Hold Ctrl/Cmd to pick multiple files."
    )

    class Meta:
        model = Product
        fields = [
            'name',
            'description',
            'price',
            'image',
            'stock',
            'category',
            'is_featured',
            'stock_threshold',
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }
