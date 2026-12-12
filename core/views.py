from django.shortcuts import render

from pages.models import Page


def home(request):
    # La web es personal: solo se muestran las páginas del usuario con sesión.
    latest = Page.objects.filter(author=request.user)[:3] if request.user.is_authenticated else []
    return render(request, "core/home.html", {"latest_pages": latest})
