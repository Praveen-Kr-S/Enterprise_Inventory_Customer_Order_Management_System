

from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('inventory/',include("Inventory.urls")),
    path('customers/',include("CustomerManagement.urls")),
    path('orders/',include("OrderManagement.urls")),
    path('',include("Authentication.urls")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
