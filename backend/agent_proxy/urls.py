from django.urls import path

from .views import chat_agent, compteur

urlpatterns = [
    path("agent/chat/", chat_agent),
    path("counter/", compteur),
    path("counter/<str:action>/", compteur),
]
