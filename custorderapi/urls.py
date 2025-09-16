from rest_framework.routers import DefaultRouter
from .views import CustomerViewSet, OrderItemViewSet, OrderViewSet

router = DefaultRouter()
router.register(r'customers/', CustomerViewSet)
router.register(r'orderitems/', OrderItemViewSet)
router.register(r'orders/', OrderViewSet)

urlpatterns = router.urls