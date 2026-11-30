from rest_framework.routers import DefaultRouter
from .views import ApiUserViewSet

router = DefaultRouter()
router.register('users', ApiUserViewSet)

urlpatterns = router.urls
