from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _


# Create your models here.
class Noticia(models.Model):
    titulo = models.CharField(_("Título da Notícia"), max_length=256)
    texto = models.TextField(_("Corpo da Notícia"))
    categoria = models.ForeignKey(
        "categorias.Categoria",
        verbose_name=_("Categoria da Notícia"),
        on_delete=models.PROTECT,
    )
    tags = models.ManyToManyField("tags.Tag", verbose_name=_("Tags da Notícia"))

    class Meta:
        verbose_name = _("noticia")
        verbose_name_plural = _("noticias")

    def __str__(self):
        return self.titulo


class Perfil(models.Model):
    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL, verbose_name=_("Usuário"), on_delete=models.CASCADE
    )
    bio = models.TextField(_("Biografia"), blank=True)

    class Meta:
        verbose_name = _("perfil")
        verbose_name_plural = _("perfis")

    def __str__(self):
        return self.usuario.username
