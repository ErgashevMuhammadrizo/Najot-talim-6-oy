from django import forms
from .models import Product
from suplire.models import Supplier
from catigoriy.models import Category

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'product_name',
            'supplier',
            'category',
            'quantity_per_unit',
            'unit_price',
            'units_in_stock',
            'units_on_order',
            'reorder_level',
            'discontinued'
        ]

    product_name = forms.CharField(
        max_length=255,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Product name',
            'required': True,
        }),
        label='Product name'
    )

    supplier = forms.ModelChoiceField(
        queryset=Supplier.objects.all(),
        widget=forms.Select(attrs={
            'class': 'form-select',
            'required': True,
        }),
        label='Supplier'
    )

    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        widget=forms.Select(attrs={
            'class': 'form-select',
            'required': True,
        }),
        label='Category'
    )

    quantity_per_unit = forms.CharField(
        max_length=255,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Quantity per unit',
        }),
        label='Quantity per unit'
    )

    unit_price = forms.DecimalField(
        max_digits=10,
        decimal_places=2,
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'step': '0.01',
            'placeholder': 'Price',
        }),
        label='Unit price'
    )

    units_in_stock = forms.IntegerField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Units in stock',
        }),
        label='Units in stock'
    )

    units_on_order = forms.IntegerField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Units on order',
        }),
        label='Units on order'
    )

    reorder_level = forms.IntegerField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Reorder level',
        }),
        label='Reorder level'
    )

    discontinued = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(attrs={
            'class': 'form-check-input',
        }),
        label='Discontinued'
    )
