from django.db import models
from employee.models.department_mst_model import DepartmentMstModel
from employee.models.designation_mst_model import DesignationMstModel
from employee.models.location_mst_model import LocationMstModel
from employee.models.modelsBase.EmployeeBaseModel import EmployeeBaseModel


class EmployeeDtl(EmployeeBaseModel):
    department = models.ForeignKey(
        DepartmentMstModel,
        on_delete=models.PROTECT,
        related_name="employee_department"
    )

    designation = models.ForeignKey(
        DesignationMstModel,
        on_delete=models.PROTECT,
        related_name="employee_designation"
    )

    location = models.ForeignKey(
        LocationMstModel,
        on_delete=models.PROTECT,
        related_name="employee_location"
    )

    manager = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='employee_manager'
    )

    class Meta:
        db_table = "employee_dtl"