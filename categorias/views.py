from django.contrib import messages
from django.db.models import ProtectedError
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CategoriaForm
from .models import Categoria


def lista_categorias(request):
    context = {
        "objetos": Categoria.objects.all(),
        "titulo_secao": "Organização",
        "titulo": "Categorias",
        "descricao": "Categorias cadastradas para organizar as notícias.",
        "url_adicionar": "categorias:adicionar_categoria",
        "url_editar": "categorias:editar_categoria",
        "texto_adicionar": "Adicionar categoria",
        "mensagem_vazia": "Nenhuma categoria cadastrada.",
    }
    return render(request, "crud/listar.html", context)


def adicionar_categoria(request):
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Categoria cadastrada com sucesso!")
            return redirect("categorias:lista_categorias")
        messages.error(request, "Corrija os erros abaixo e tente novamente.")
    else:
        form = CategoriaForm()

    context = {
        "form": form,
        "titulo_secao": "Organização",
        "titulo": "Adicionar categoria",
        "descricao": "Adicione uma nova categoria.",
    }
    return render(request, "crud/editar.html", context)


def editar_categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == "POST":
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            messages.success(request, "Categoria atualizada com sucesso!")
            return redirect("categorias:lista_categorias")
        messages.error(request, "Corrija os erros abaixo e tente novamente.")
    else:
        form = CategoriaForm(instance=categoria)

    context = {
        "form": form,
        "object": categoria,
        "titulo_secao": "Organização",
        "titulo": "Editar categoria",
        "descricao": "Altere os dados da categoria.",
        "url_excluir": "categorias:excluir_categoria",
    }
    return render(request, "crud/editar.html", context)


def excluir_categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == "POST":
        try:
            categoria.delete()
        except ProtectedError:
            messages.error(
                request,
                "Não é possível excluir esta categoria, pois existem notícias vinculadas a ela.",
            )
            return redirect("categorias:lista_categorias")
        messages.success(request, "Categoria excluída com sucesso!")
        return redirect("categorias:lista_categorias")

    context = {
        "object": categoria,
        "titulo_secao": "Organização",
        "titulo": "Excluir categoria",
        "descricao": "Exclua uma categoria.",
        "confirmacao": "Tem certeza que deseja excluir",
        "aviso_exclusao": (
            "Se houver notícias vinculadas, a exclusão poderá ser impedida "
            "pelo relacionamento configurado."
        ),
        "url_cancelar": "categorias:editar_categoria",
    }
    return render(request, "crud/excluir.html", context)
