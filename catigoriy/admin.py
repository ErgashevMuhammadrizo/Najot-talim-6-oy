from django.contrib import admin
from .models import Category

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id' , 'category_name', 'description' )
    list_display_links = ('category_name', 'id')
    search_fields = ('category_name',)
    

admin.site.register(Category , CategoryAdmin )
