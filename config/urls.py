from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('admin/', admin.site.urls),

    # Apps
    path('products/', include('products.urls')),
    path('suplire/', include('suplire.urls')),
    path('categories/', include('catigoriy.urls')),
    path('orders/', include('orders.urls')),
    path('order_details/', include('order_datails.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
