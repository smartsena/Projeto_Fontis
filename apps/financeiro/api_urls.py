from rest_framework.routers import DefaultRouter
from .views import ContribuicaoViewSet

router = DefaultRouter()
router.register(r'', ContribuicaoViewSet, basename='contribuicao-api')

urlpatterns = router.urls
