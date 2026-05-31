from rest_framework import serializers
from employee.models.location_mst_model import (
    LocationMstModel
)

class LocationMstSerializer(serializers.ModelSerializer):
    class Meta:
        model = LocationMstModel
        fields = "__all__"