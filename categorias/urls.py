from django.urls import path

from .views import (
    adicionar_categoria,
    editar_categoria,
    excluir_categoria,
    lista_categorias,
)

app_name = "categorias"

urlpatterns = [
    path("", lista_categorias, name="lista_categorias"),
    path("adicionar/", adicionar_categoria, name="adicionar_categoria"),
    path("<int:pk>/editar/", editar_categoria, name="editar_categoria"),
    path("<int:pk>/excluir/", excluir_categoria, name="excluir_categoria"),
]
