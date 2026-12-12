import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


def asignar_autor_a_paginas_antiguas(apps, schema_editor):
    """
    Las páginas creadas antes de que existiera el autor se asignan al superusuario
    más antiguo o, si no hay, al usuario más antiguo. Se pueden reasignar luego en /admin/.
    """
    Page = apps.get_model('pages', 'Page')
    app_label, model_name = settings.AUTH_USER_MODEL.split('.')
    User = apps.get_model(app_label, model_name)
    dueno = (
        User.objects.filter(is_superuser=True).order_by('pk').first()
        or User.objects.order_by('pk').first()
    )
    if dueno:
        Page.objects.filter(author__isnull=True).update(author=dueno)


class Migration(migrations.Migration):

    dependencies = [
        ('pages', '0002_alter_page_options_remove_page_order_page_image'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.AddField(
            model_name='page',
            name='author',
            field=models.ForeignKey(
                blank=True, null=True,
                on_delete=django.db.models.deletion.CASCADE,
                related_name='pages', to=settings.AUTH_USER_MODEL, verbose_name='Autor',
            ),
        ),
        migrations.RunPython(asignar_autor_a_paginas_antiguas, migrations.RunPython.noop),
    ]
