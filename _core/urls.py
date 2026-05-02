from django.contrib import admin
from django.urls import include, path
from _core import settings
from a_home.views import *
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('allauth.urls')),
    path('', home_view, name='home'),
    path('users/', include('a_users.urls')),
    
    path("__reload__/", include("django_browser_reload.urls")),
]

# Only used in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)