from rest_framework.routers import DefaultRouter

from .views import CategorieViewSet, DepartementViewSet, DocumentViewSet, TagViewSet

router = DefaultRouter()
router.register("documents", DocumentViewSet)
router.register("categories", CategorieViewSet)
router.register("departements", DepartementViewSet)
router.register("tags", TagViewSet)

urlpatterns = router.urls
