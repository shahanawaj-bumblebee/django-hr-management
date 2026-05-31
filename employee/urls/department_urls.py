from rest_framework.routers import DefaultRouter
from employee.views.department_views import DepartmentViewSet

router = DefaultRouter()

router.register(
    r'departments',
    DepartmentViewSet,
    basename='departments'
)

urlpatterns = router.urls