"""
Aiguillage des adresses (URL) du site vers les vues.

Chaque application d'iplus1 aura son propre fichier urls.py, branché ici
avec include(). On garde ainsi ce fichier court.
"""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
]
