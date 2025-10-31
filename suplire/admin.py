from django.contrib import admin
from .models import Supplier

class SupplierAdmin:
    list_display = ('id' , 'company_name', 'contact_name' , 'contact_title' )
    list_display_links = ('category_company_namename', 'id')
    search_fields = ('contact_title',)

admin.site.register(Supplier)