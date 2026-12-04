# python manage.py creer_demo : crée deux comptes de test et quelques documents
from django.contrib.auth.models import Group, User
from django.core.management.base import BaseCommand

from documents.models import Categorie, Departement, Document


class Command(BaseCommand):
    help = "Crée les comptes admin_demo et reader_demo (mot de passe : docflow123) et des documents d'exemple"

    def handle(self, *args, **options):
        for nom, groupe in [("admin_demo", "Admin"), ("reader_demo", "Reader")]:
            user, cree = User.objects.get_or_create(username=nom)
            if cree:
                user.set_password("docflow123")
                user.save()
            user.groups.add(Group.objects.get(name=groupe))

        facture, _ = Categorie.objects.get_or_create(nom="Facture")
        contrat, _ = Categorie.objects.get_or_create(nom="Contrat")
        info, _ = Departement.objects.get_or_create(code="INF", defaults={"nom": "Informatique"})
        admin = User.objects.get(username="admin_demo")
        exemples = [
            ("Facture fournisseur mars", facture, "valide", "Facture de 45 000 DA pour du matériel informatique."),
            ("Contrat de maintenance", contrat, "en_attente", "Contrat d'un an pour la maintenance des serveurs."),
            ("Facture électricité", facture, "brouillon", "Facture trimestrielle d'électricité du département."),
        ]
        for titre, categorie, statut, contenu in exemples:
            Document.objects.get_or_create(
                titre=titre,
                defaults={"categorie": categorie, "departement": info, "statut": statut,
                          "contenu": contenu, "proprietaire": admin},
            )
        self.stdout.write(self.style.SUCCESS("Comptes admin_demo et reader_demo créés (mot de passe : docflow123)"))
