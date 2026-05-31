from rest_framework.routers import DefaultRouter

from employee.views.employee_views import EmployeeViewSet

router = DefaultRouter()

router.register(
    r'employees',
    EmployeeViewSet,
    basename='employees'
)

urlpatterns = router.urls