from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsAdminOrReadOnly(BasePermission):
    """Groupe Reader : lecture seule. Groupe Admin : lecture, ajout, modification, suppression."""

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        if request.method in SAFE_METHODS:  # GET, HEAD, OPTIONS : consulter
            return True
        return request.user.groups.filter(name="Admin").exists()
