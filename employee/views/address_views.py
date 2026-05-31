from rest_framework import viewsets
from employee.models.employee_address_model import (
    EmployeeAddressModel
)
from employee.serializers.employee_address_serializers import (
    EmployeeAddressSerializer
)


class AddressViewSet(viewsets.ModelViewSet):
    queryset = EmployeeAddressModel.objects.all()
    serializer_class = EmployeeAddressSerializer