from django.db import models
from employee.models.modelsBase.EmployeeBaseModel import(
    EmployeeAddressBaseModel
)


class EmployeeAddressModel(EmployeeAddressBaseModel):
    class Meta:
        verbose_name="Employee Address Table"
        db_table = "employee_address_dtl"