from rest_framework import serializers

from .models import Categorie, Departement, Document, Tag


class CategorieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categorie
        fields = ["id", "nom", "description"]


class DepartementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Departement
        fields = ["id", "nom", "code"]


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ["id", "nom"]


class DocumentSerializer(serializers.ModelSerializer):
    # Le propriétaire n'est jamais envoyé par le client : Django le prend dans le JWT
    proprietaire = serializers.ReadOnlyField(source="proprietaire.username")
    categorie_nom = serializers.ReadOnlyField(source="categorie.nom")

    class Meta:
        model = Document
        fields = ["id", "titre", "description", "contenu", "statut", "date_depot",
                  "categorie", "categorie_nom", "departement", "proprietaire", "tags"]
