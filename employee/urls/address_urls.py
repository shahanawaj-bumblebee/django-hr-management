from rest_framework.routers import DefaultRouter
from employee.views.address_views import AddressViewSet

router = DefaultRouter()

router.register(
    r'address',
    AddressViewSet,
    basename='address'
)

urlpatterns = router.urls