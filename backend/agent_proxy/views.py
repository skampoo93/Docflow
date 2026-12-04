# Étape 9 : Django est le point de passage obligatoire entre Next.js et FastAPI.
import json

import httpx
from django.conf import settings
from django.http import JsonResponse, StreamingHttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from rest_framework.decorators import api_view
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.response import Response
from rest_framework_simplejwt.authentication import JWTAuthentication

# Outils de l'agent permis pour chaque groupe
OUTILS_LECTURE = ["lister_documents", "consulter_document"]
OUTILS_ADMIN = OUTILS_LECTURE + ["changer_statut", "supprimer_document"]


def outils_autorises(user):
    if user.groups.filter(name="Admin").exists():
        return OUTILS_ADMIN
    return OUTILS_LECTURE


@csrf_exempt
@require_POST
def chat_agent(request):
    """Reçoit le chat de Next.js, vérifie le JWT, puis relaie vers FastAPI en streaming."""
    try:
        resultat = JWTAuthentication().authenticate(request)
    except AuthenticationFailed:
        resultat = None
    if resultat is None:
        return JsonResponse({"detail": "Non authentifié"}, status=401)
    user, jeton = resultat

    corps = json.loads(request.body)  # requête au format AG-UI
    corps.setdefault("state", {})
    corps["state"]["outils_autorises"] = outils_autorises(user)  # Django choisit les outils
    corps["state"]["jwt"] = str(jeton)  # les outils rappelleront l'API Django avec ce JWT

    def flux():  # itérateur synchrone : adapté au serveur de développement (WSGI)
        with httpx.Client(timeout=None) as client:
            with client.stream(
                "POST",
                settings.AGENT_URL,
                json=corps,
                headers={"X-Internal-Secret": settings.AGENT_SECRET, "Accept": "text/event-stream"},
            ) as reponse:
                for morceau in reponse.iter_bytes():
                    yield morceau

    return StreamingHttpResponse(flux(), content_type="text/event-stream")


@api_view(["GET", "POST"])
def compteur(request, action=None):
    """Le compteur de l'étape 4 passe lui aussi par Django (JWT obligatoire)."""
    headers = {"X-Internal-Secret": settings.AGENT_SECRET}
    if request.method == "GET":
        r = httpx.get(f"{settings.FASTAPI_URL}/counter", headers=headers)
    elif action in ("increment", "decrement"):
        r = httpx.post(f"{settings.FASTAPI_URL}/counter/{action}", headers=headers)
    else:
        return Response({"detail": "Action inconnue"}, status=400)
    return Response(r.json(), status=r.status_code)
