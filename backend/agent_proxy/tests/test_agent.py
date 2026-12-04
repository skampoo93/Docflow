import json
from unittest import mock

import httpx
from django.contrib.auth.models import Group, User
from django.test import TestCase, override_settings
from rest_framework_simplejwt.tokens import AccessToken


@override_settings(AGENT_SECRET="secret-test")
class RelaisAgentTests(TestCase):
    def setUp(self):
        self.reader = User.objects.create_user("yanis", password="x")
        self.reader.groups.add(Group.objects.get(name="Reader"))
        self.admin = User.objects.create_user("amina", password="x")
        self.admin.groups.add(Group.objects.get(name="Admin"))

    def relayer(self, user):
        envoye = {}

        def faux_fastapi(request):
            envoye["corps"] = json.loads(request.content)
            envoye["secret"] = request.headers.get("X-Internal-Secret")
            return httpx.Response(200, content=b'data: {"type": "RUN_STARTED"}\n\n')

        vrai_client = httpx.Client
        with mock.patch("agent_proxy.views.httpx.Client",
                        lambda **kw: vrai_client(transport=httpx.MockTransport(faux_fastapi), **kw)):
            r = self.client.post("/api/agent/chat/", data=json.dumps({"messages": []}),
                                 content_type="application/json",
                                 HTTP_AUTHORIZATION=f"Bearer {AccessToken.for_user(user)}")
            contenu = b"".join(r.streaming_content)
        return r, contenu, envoye

    def test_sans_jwt(self):
        r = self.client.post("/api/agent/chat/", data="{}", content_type="application/json")
        self.assertEqual(r.status_code, 401)

    def test_reader_recoit_seulement_les_outils_de_lecture(self):
        r, contenu, envoye = self.relayer(self.reader)
        self.assertEqual(r.status_code, 200)
        self.assertIn(b"RUN_STARTED", contenu)
        self.assertEqual(envoye["corps"]["state"]["outils_autorises"], ["lister_documents", "consulter_document"])
        self.assertEqual(envoye["secret"], "secret-test")

    def test_admin_recoit_tous_les_outils(self):
        _, _, envoye = self.relayer(self.admin)
        self.assertIn("supprimer_document", envoye["corps"]["state"]["outils_autorises"])
