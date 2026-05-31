from rest_framework import viewsets
from employee.models import DesignationMstModel
from employee.serializers.designation_mst_serializers import DesignationMstSerializer


class DesignationViewSet(viewsets.ModelViewSet):
    queryset = DesignationMstModel.objects.all().order_by('-id')
    serializer_class = DesignationMstSerializer