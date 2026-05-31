from rest_framework import serializers
from employee.models.employee_address_model import(
    EmployeeAddressModel
    )

class EmployeeAddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeAddressModel
        fields = "__all__"