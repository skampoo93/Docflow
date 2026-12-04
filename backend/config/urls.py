from django.contrib import admin
from django.urls import include, path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/token/", TokenObtainPairView.as_view()),          # login : renvoie access + refresh
    path("api/token/refresh/", TokenRefreshView.as_view()),     # nouveau jeton access
    path("api/", include("documents.urls")),
    path("api/", include("agent_proxy.urls")),
]
