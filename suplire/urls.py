from django.urls import path
from . import views

urlpatterns = [
    path('suppliers/', views.suppliers_view, name='suppliers'),
    path('suppliers/update/<int:id>/', views.update_supplire_view, name='update_supplier'),
    path('delete/<int:id>/', views.delete_suplire_view, name='delete_suplire'),
]
