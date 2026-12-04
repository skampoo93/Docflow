from rest_framework import viewsets

from .models import Categorie, Departement, Document, Tag
from .permissions import IsAdminOrReadOnly
from .serializers import CategorieSerializer, DepartementSerializer, DocumentSerializer, TagSerializer


class CategorieViewSet(viewsets.ModelViewSet):
    queryset = Categorie.objects.all()
    serializer_class = CategorieSerializer
    permission_classes = [IsAdminOrReadOnly]


class DepartementViewSet(viewsets.ModelViewSet):
    queryset = Departement.objects.all()
    serializer_class = DepartementSerializer
    permission_classes = [IsAdminOrReadOnly]


class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    permission_classes = [IsAdminOrReadOnly]


class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.select_related("categorie", "proprietaire").prefetch_related("tags")
    serializer_class = DocumentSerializer
    permission_classes = [IsAdminOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(proprietaire=self.request.user)
