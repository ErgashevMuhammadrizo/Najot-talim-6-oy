from django.urls import path
from . import views

urlpatterns = [
    path('products/', views.products_view, name='products'),
    path('delete/<int:id>/', views.delete_product_view, name='delete_product'),
    path('update/<int:id>/', views.update_product_view, name='update_product'),
]
