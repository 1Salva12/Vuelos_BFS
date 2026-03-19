from django.contrib import admin
from django.urls import path, include # Agrega include aquí

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('buscador.urls')), # Esto conecta con tu app
]