from django.urls import path
from . import views

urlpatterns = [
    path('orders/', views.orders_view, name='orders'),
    path('orders/update/<int:id>/', views.update_order_view, name='update_order'),
    path('delete/<int:order_id>/', views.delete_order_view, name='delete_order'),
    path('details/<int:order_id>/', views.order_details_view, name='order_details'),
]
