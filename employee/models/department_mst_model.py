from django.db import models
from employee.models.modelsBase.EmployeeBaseModel import(
    DepartmentMstBaseModel
)


class DepartmentMstModel(DepartmentMstBaseModel):
    class Meta:
        verbose_name="Department Table"
        db_table = "department_mst"
        


