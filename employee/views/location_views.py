from rest_framework import viewsets
from employee.models import LocationMstModel
from employee.serializers import LocationMstSerializer


class LocationViewSet(viewsets.ModelViewSet):
    queryset = LocationMstModel.objects.all().order_by('-id')
    serializer_class = LocationMstSerializer