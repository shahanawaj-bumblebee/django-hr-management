from rest_framework import serializers
from employee.models.designation_mst_model import (
    DesignationMstModel
    )

class DesignationMstSerializer(serializers.ModelSerializer):
    class Meta:
        model = DesignationMstModel
        fields = "__all__"
        
    