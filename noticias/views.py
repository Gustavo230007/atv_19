from django.shortcuts import render

from .models import Noticia, Perfil


def lista_noticias(request):
    noticias = Noticia.objects.select_related("categoria").prefetch_related("tags")
    return render(request, "noticias/noticias_lista.html", {"noticias": noticias})


def perfil(request):
    perfis = Perfil.objects.select_related("usuario")
    return render(request, "noticias/perfil.html", {"perfis": perfis})
