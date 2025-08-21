from rest_framework.routers import DefaultRouter
from .views_v2 import BookViewSetV2

router = DefaultRouter()
router.register(r'books', BookViewSetV2)

urlpatterns = router.urls