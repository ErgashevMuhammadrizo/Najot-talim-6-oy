from django.contrib import admin
from .models import Product

class ProductAdmin(admin.ModelAdmin):
    list_display = ('id' , 'product_name', 'supplier' , 'category' ,  'discontinued')
    list_display_links = ('product_name', 'id')
    search_fields = ('product_name',)
    

admin.site.register(Product , ProductAdmin)