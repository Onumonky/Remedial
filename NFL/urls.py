from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('liga.urls')),  # <- conecta todas las urls de tu app
]
