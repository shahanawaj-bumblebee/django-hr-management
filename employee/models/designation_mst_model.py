from django.db import models
from employee.models.modelsBase.EmployeeBaseModel import (
    DesignationMstBaseModel
)


class DesignationMstModel(DesignationMstBaseModel):
    class Meta:
        verbose_name="designation Table"
        db_table = "designation_Mst"