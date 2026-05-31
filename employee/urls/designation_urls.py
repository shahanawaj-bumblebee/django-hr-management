from rest_framework.routers import DefaultRouter

from employee.views.designation_views import DesignationViewSet

router = DefaultRouter()

router.register(
    r'designations',
    DesignationViewSet,
    basename='designations'
)

urlpatterns = router.urls