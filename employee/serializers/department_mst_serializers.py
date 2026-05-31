from rest_framework import serializers
from employee.models.department_mst_model import (
    DepartmentMstModel
)


class DepartmentMstSerializer(serializers.ModelSerializer):
    class Meta:
        model = DepartmentMstModel
        fields = "__all__"