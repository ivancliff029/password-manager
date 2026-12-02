
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('passwords/', include('passwords.urls')),
    path('generator/',include('generator.urls'))
]
