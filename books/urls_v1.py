from rest_framework.routers import DefaultRouter
from .views_v1 import BookViewSetV1

router = DefaultRouter()
router.register(r'books', BookViewSetV1)

urlpatterns = router.urls