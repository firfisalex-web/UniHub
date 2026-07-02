"""
URL configuration for unihub_project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
   
    path('admin/', admin.site.urls),
    
    # Σύνδεση των URLs της εφαρμογής hub με χρήση του namespace 'hub'
    path('', include('hub.urls', namespace='hub')),
]

# Σερβίρισμα των μεταφορτωμένων αρχείων (Media Files) κατά την ανάπτυξη
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)