from django.contrib import admin
from .models import Order

class OrderAdmin(admin.ModelAdmin):
    list_display = ('id' , 'product', 'quantity' , 'order_date' , 'deleted' )
    list_display_links = ('product', 'id')
    search_fields = ('product',)
    

admin.site.register(Order , OrderAdmin )