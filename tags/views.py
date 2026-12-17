from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TagForm
from .models import Tag


def listar_tags(request):
    context = {
        "objetos": Tag.objects.all(),
        "titulo_secao": "Organização",
        "titulo": "Tags",
        "descricao": "Tags disponíveis para classificar as notícias.",
        "url_adicionar": "tags:adicionar_tag",
        "url_editar": "tags:editar_tag",
        "texto_adicionar": "Adicionar tag",
        "mensagem_vazia": "Nenhuma tag cadastrada.",
    }
    return render(request, "crud/listar.html", context)


def adicionar_tag(request):
    if request.method == "POST":
        form = TagForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Tag cadastrada com sucesso!")
            return redirect("tags:listar_tags")
        messages.error(request, "Corrija os erros abaixo e tente novamente.")
    else:
        form = TagForm()

    context = {
        "form": form,
        "titulo_secao": "Organização",
        "titulo": "Adicionar tag",
        "descricao": "Adicione uma nova tag.",
    }
    return render(request, "crud/editar.html", context)


def editar_tag(request, pk):
    tag = get_object_or_404(Tag, pk=pk)
    if request.method == "POST":
        form = TagForm(request.POST, instance=tag)
        if form.is_valid():
            form.save()
            messages.success(request, "Tag atualizada com sucesso!")
            return redirect("tags:listar_tags")
        messages.error(request, "Corrija os erros abaixo e tente novamente.")
    else:
        form = TagForm(instance=tag)

    context = {
        "form": form,
        "object": tag,
        "titulo_secao": "Organização",
        "titulo": "Editar tag",
        "descricao": "Altere os dados da tag.",
        "url_excluir": "tags:excluir_tag",
    }
    return render(request, "crud/editar.html", context)


def excluir_tag(request, pk):
    tag = get_object_or_404(Tag, pk=pk)
    if request.method == "POST":
        tag.delete()
        messages.success(request, "Tag excluída com sucesso!")
        return redirect("tags:listar_tags")

    context = {
        "object": tag,
        "titulo_secao": "Organização",
        "titulo": "Excluir tag",
        "descricao": "Exclua uma tag.",
        "confirmacao": "Tem certeza de que deseja excluir",
        "url_cancelar": "tags:editar_tag",
    }
    return render(request, "crud/excluir.html", context)
