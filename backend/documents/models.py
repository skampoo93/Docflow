from django.contrib.auth.models import User
from django.db import models


class Categorie(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.nom


class Departement(models.Model):
    nom = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.nom


class Tag(models.Model):
    nom = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nom


class Document(models.Model):
    class Statut(models.TextChoices):
        BROUILLON = "brouillon", "Brouillon"
        EN_ATTENTE = "en_attente", "En attente"
        VALIDE = "valide", "Validé"
        ARCHIVE = "archive", "Archivé"

    titre = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    contenu = models.TextField(blank=True)
    statut = models.CharField(max_length=20, choices=Statut.choices, default=Statut.BROUILLON)
    date_depot = models.DateTimeField(auto_now_add=True)
    categorie = models.ForeignKey(Categorie, on_delete=models.PROTECT, related_name="documents")
    departement = models.ForeignKey(Departement, on_delete=models.PROTECT, related_name="documents")
    proprietaire = models.ForeignKey(User, on_delete=models.CASCADE, related_name="documents")
    tags = models.ManyToManyField(Tag, blank=True, related_name="documents")

    class Meta:
        ordering = ["-date_depot"]

    def __str__(self):
        return self.titre
