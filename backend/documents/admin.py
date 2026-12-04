from django.contrib import admin

from .models import Categorie, Departement, Document, Tag

admin.site.register(Categorie)
admin.site.register(Departement)
admin.site.register(Tag)


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ["titre", "statut", "categorie", "departement", "proprietaire", "date_depot"]
    list_filter = ["statut", "categorie"]
