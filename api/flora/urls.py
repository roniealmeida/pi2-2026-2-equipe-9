from rest_framework.routers import DefaultRouter

from flora.views import FloraSpeciesViewSet


router = DefaultRouter()
router.register(r"plants", FloraSpeciesViewSet, basename="flora")

urlpatterns = router.urls