from rest_framework.routers import DefaultRouter
from .views import CongregacaoViewSet

router = DefaultRouter()
router.register(r'', CongregacaoViewSet, basename='congregacao-api')

urlpatterns = router.urls
