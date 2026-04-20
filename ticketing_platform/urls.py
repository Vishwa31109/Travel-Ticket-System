"""
URL configuration for ticketing_platform project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('ticketing_app.api.urls')),
    path('', include('ticketing_app.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
