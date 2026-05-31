from django.db.models import Q
from rest_framework import viewsets
from rest_framework import status
from rest_framework.response import Response
from rest_framework.pagination import (PageNumberPagination)
from employee.serializers import EmployeeDtlSerializer
from employee.validators import (EmployeeValidator)
from employee.models.employee_model import EmployeeDtl


class EmployeePagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100


class EmployeeViewSet(viewsets.ModelViewSet):
    serializer_class = EmployeeDtlSerializer
    pagination_class = (EmployeePagination)
    queryset = EmployeeDtl.objects.select_related(
        'department',
        'designation',
        'location',
        'manager'
    ).all().order_by('-id')
    
    def get_queryset(self):
        queryset = super().get_queryset()
        department_id = (self.request.query_params.get('department_id'))
        designation_id = (self.request.query_params.get('designation_id'))
        location_id = (self.request.query_params.get('location_id'))
        is_active = (self.request.query_params.get('is_active'))
        search = (self.request.query_params.get('search'))
        if department_id:
            queryset = queryset.filter(department_id=department_id)
        if designation_id:
            queryset = queryset.filter(designation_id=designation_id)
        if location_id:
            queryset = queryset.filter(location_id=location_id)
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')
        if search:
            queryset = queryset.filter(
                Q(
                    first_name__icontains=search
                ) |
                Q(
                    last_name__icontains=search
                ) |
                Q(
                    email__icontains=search
                ) |
                Q(
                    employee_code__icontains=search
                )
            )
        return queryset

    def delete(self,request,*args,**kwargs):
        employee = self.get_object()
        EmployeeValidator.validate_manager_delete(employee)
        employee.is_active = False
        employee.save()
        return Response(
            {
                "message":
                "Employee soft deleted successfully."
            },
            status=status.HTTP_200_OK
        )