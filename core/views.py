from django.shortcuts import render


def accueil(request):
    """Page d'accueil, visible sans compte (story 1, version minimale)."""
    return render(request, "core/accueil.html")
