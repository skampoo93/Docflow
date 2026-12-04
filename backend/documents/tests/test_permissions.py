from django.contrib.auth.models import Group, User
from rest_framework.test import APITestCase

from documents.models import Categorie, Departement


class PermissionsTests(APITestCase):
    def setUp(self):
        self.admin = User.objects.create_user("amina", password="motdepasse123")
        self.admin.groups.add(Group.objects.get(name="Admin"))
        self.reader = User.objects.create_user("yanis", password="motdepasse123")
        self.reader.groups.add(Group.objects.get(name="Reader"))
        self.cat = Categorie.objects.create(nom="Facture")
        self.dep = Departement.objects.create(nom="Informatique", code="INF")

    def connecter(self, username):
        r = self.client.post("/api/token/", {"username": username, "password": "motdepasse123"})
        self.assertEqual(r.status_code, 200)
        self.client.credentials(HTTP_AUTHORIZATION="Bearer " + r.data["access"])

    def test_groupes_crees(self):
        self.assertTrue(Group.objects.filter(name="Admin").exists())
        self.assertTrue(Group.objects.filter(name="Reader").exists())

    def test_sans_jwt_refuse(self):
        self.assertEqual(self.client.get("/api/documents/").status_code, 401)

    def test_reader_consulte_seulement(self):
        self.connecter("yanis")
        self.assertEqual(self.client.get("/api/documents/").status_code, 200)
        r = self.client.post("/api/documents/", {"titre": "X", "categorie": self.cat.id, "departement": self.dep.id})
        self.assertEqual(r.status_code, 403)

    def test_admin_ajoute_modifie_supprime(self):
        self.connecter("amina")
        r = self.client.post("/api/documents/", {"titre": "Facture mars", "categorie": self.cat.id, "departement": self.dep.id})
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.data["proprietaire"], "amina")
        doc = f"/api/documents/{r.data['id']}/"
        self.assertEqual(self.client.patch(doc, {"statut": "valide"}).status_code, 200)
        self.assertEqual(self.client.delete(doc).status_code, 204)
