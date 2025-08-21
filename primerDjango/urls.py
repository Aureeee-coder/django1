from django.contrib import admin
from django.urls import path, include
import firstApp
import secondApp

urlpatterns = [
    path('admin/', admin.site.urls),
    path("firstApp/", include('firstApp.urls')),
    path("secondApp/", include('secondApp.urls')),
]
