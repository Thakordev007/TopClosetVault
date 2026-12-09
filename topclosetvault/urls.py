from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('django-admin/', admin.site.urls),   # Django's built-in admin
    path('account/', include('user_panel.urls')),
    path('staff/', include('staff_panel.urls')),
    path('manage/', include('web_admin.urls')),
    path('', include('public_website.urls')),
]
