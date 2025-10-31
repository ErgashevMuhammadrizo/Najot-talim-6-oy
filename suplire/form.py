from django import forms
from .models import Supplier

class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = [
            'company_name', 'contact_name', 'contact_title',
            'address', 'city', 'region', 'postal_code',
            'country', 'phone', 'fax', 'homepage'
        ]
        widgets = {
            'company_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Company name',
                'required': True,
            }),
            'contact_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Contact name',
            }),
            'contact_title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Contact title',
            }),
            'address': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Address',
            }),
            'city': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'City',
            }),
            'region': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Region',
            }),
            'postal_code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Postal code',
            }),
            'country': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Country',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Phone',
            }),
            'fax': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Fax',
            }),
            'homepage': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'Homepage (optional)',
            }),
        }
        labels = {
            'company_name': 'Company name',
            'contact_name': 'Contact name',
            'contact_title': 'Contact title',
            'address': 'Address',
            'city': 'City',
            'region': 'Region',
            'postal_code': 'Postal code',
            'country': 'Country',
            'phone': 'Phone',
            'fax': 'Fax',
            'homepage': 'Homepage',
        }
