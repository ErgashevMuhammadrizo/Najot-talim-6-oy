from django.urls import path
from . import views

urlpatterns = [
    path('categories/', views.categories_view, name='categories'),
   path('delete/<int:id>/', views.delete_category_view, name='delete_category'),
   path('update/<int:id>/', views.update_category_view, name='update_category'),
]
