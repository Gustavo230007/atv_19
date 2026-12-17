from django.urls import path

from .views import (
    adicionar_tag,
    editar_tag,
    excluir_tag,
    listar_tags,
)

app_name = "tags"

urlpatterns = [
    path("", listar_tags, name="listar_tags"),
    path("adicionar/", adicionar_tag, name="adicionar_tag"),
    path("<int:pk>/editar/", editar_tag, name="editar_tag"),
    path("<int:pk>/excluir/", excluir_tag, name="excluir_tag"),
]
