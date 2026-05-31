from rest_framework.routers import DefaultRouter

from employee.views.location_views import LocationViewSet

router = DefaultRouter()

router.register(
    r'locations',
    LocationViewSet,
    basename='locations'
)

urlpatterns = router.urls