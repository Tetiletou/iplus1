from django.urls import path

from . import views

# Le nom d'espace « core » permet d'écrire {% url 'core:accueil' %}
# dans les gabarits au lieu de coder l'adresse en dur.
app_name = "core"

urlpatterns = [
    path("", views.accueil, name="accueil"),
]
