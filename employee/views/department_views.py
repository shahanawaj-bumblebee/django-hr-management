from rest_framework import viewsets
from employee.models.department_mst_model import (
    DepartmentMstModel
)
from employee.serializers.department_mst_serializers import (
    DepartmentMstSerializer
)


class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = DepartmentMstModel.objects.all()
    serializer_class = DepartmentMstSerializer