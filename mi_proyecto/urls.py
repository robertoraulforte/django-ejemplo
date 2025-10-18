from django.contrib import admin
from django.urls import path
from blog.views import inicio, hola

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', inicio),     # 👈 Página principal
    path('hola/', hola),  # 👈 Página secundaria
]
