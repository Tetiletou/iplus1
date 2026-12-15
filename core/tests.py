from django.test import TestCase
from django.urls import reverse


class AccueilTests(TestCase):
    """Vérifie que le squelette fonctionne de bout en bout :
    adresse -> vue -> gabarit -> réponse HTTP."""

    def test_accueil_repond(self):
        reponse = self.client.get(reverse("core:accueil"))
        self.assertEqual(reponse.status_code, 200)

    def test_accueil_utilise_le_bon_gabarit(self):
        reponse = self.client.get(reverse("core:accueil"))
        self.assertTemplateUsed(reponse, "core/accueil.html")
        self.assertContains(reponse, "iplus1")
