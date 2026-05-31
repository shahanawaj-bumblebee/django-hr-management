from rest_framework import serializers
from employee.models.employee_model import EmployeeDtl
from employee.models.department_mst_model import DepartmentMstModel
from employee.models.designation_mst_model import DesignationMstModel
from employee.models.location_mst_model import LocationMstModel


class EmployeeDtlSerializer(serializers.ModelSerializer):
    department_id = serializers.IntegerField(write_only=True)
    designation_id = serializers.IntegerField(write_only=True)
    location_id = serializers.IntegerField(write_only=True)
    manager_id = serializers.IntegerField(
        required=False,
        allow_null=True,
        write_only=True
    )

    class Meta:
        model = EmployeeDtl
        fields = "__all__"
        
        
    def validate_mobile_number(self,value):
        if len(value) != 10:
            raise serializers.ValidationError(
                "Mobile number must be 10 digits."
            )

        return value

    def validate_salary(self,value):
        if value <= 0:
            raise serializers.ValidationError(
                "Salary must be greater than 0."
            )

        return value

    def create(self,validated_data):
        department_id = validated_data.pop("department_id")
        designation_id = validated_data.pop("designation_id")
        location_id = validated_data.pop("location_id")
        manager_id = validated_data.pop("manager_id",None)
        employee = EmployeeDtl.objects.create(
            department_id=department_id,
            designation_id=designation_id,
            location_id=location_id,
            manager_id=manager_id,
            **validated_data
        )
        return employee