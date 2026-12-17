from django.urls import path

from .views import lista_noticias, perfil

app_name = 'noticias'

urlpatterns = [
    path('', lista_noticias, name='lista_noticias'),
    path('perfil/', perfil, name='perfil'),
]