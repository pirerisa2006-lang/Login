from django.conf import settings
from django.db import models


class Page(models.Model):
    title = models.CharField(max_length=200, verbose_name='Título')
    content = models.TextField(verbose_name='Contenido')
    # Opcional a nivel de base de datos para no romper las páginas antiguas;
    # el formulario de creación sí la exige (ver pages/forms.py).
    image = models.ImageField(upload_to='pages/%Y/%m/', blank=True, verbose_name='Foto')
    # Dueño de la página. Nulo solo por compatibilidad con páginas antiguas.
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
        related_name='pages', null=True, blank=True, verbose_name='Autor',
    )
    created = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de creación')
    updated = models.DateTimeField(auto_now=True, verbose_name='Fecha de edición')

    class Meta:
        verbose_name = 'página'
        verbose_name_plural = 'páginas'
        ordering = ['-created']

    def __str__(self):
        return self.title
