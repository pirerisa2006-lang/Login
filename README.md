# webplayground

## Puesta en marcha
```
pip install -r requirements.txt
python manage.py makemigrations pages registration
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Desarrollo vs producción (settings.py)
| | Desarrollo (por defecto) | Producción |
|---|---|---|
| Variable | `DJANGO_ENV=development` | `DJANGO_ENV=production` |
| DEBUG | True | False |
| Correo | consola (se imprime en la terminal) | SMTP (`EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, ...) |
| Otros | — | `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, `collectstatic` |

## Rutas
- `/accounts/signup/` registro · `/accounts/login/` (con **usuario o correo**) · `/accounts/logout/` (POST)
- `/accounts/password_reset/` restaurar contraseña · `/accounts/password_change/` (botón en el perfil; vuelve al perfil al terminar)
- `/accounts/profile/` perfil (foto, biografía, dirección, celular, enlace; los textos se editan con el botón «Editar perfil», la foto se cambia directo) · `/accounts/profile/email/`
- `/pages/` lista y detalle solo con sesión y solo de las páginas propias (cada usuario ve únicamente las suyas; sin sesión muestra un botón para iniciar sesión); `create/`, `update/<id>/`, `delete/<id>/` requieren sesión (mixin en `pages/mixins.py`)

## Fotos (media)
Las páginas y el perfil guardan imágenes en `media/`. Con `DEBUG=True` Django las sirve solo.
En producción (p. ej. PythonAnywhere) hay que mapear la URL `/media/` a la carpeta `media/` del proyecto
en *Web → Static files* (igual que `/static/` → `staticfiles/`).
