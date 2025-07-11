from django.contrib import admin
from django.urls import path , include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/' , include('login.urls')),
    path('api/' , include('profilepage.urls')),
    path('api/', include('payment.urls')),
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
# Only for development
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)