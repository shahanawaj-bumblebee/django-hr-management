from django.db import models
from employee.models.modelsBase.EmployeeBaseModel import(
    LocationMstBaseModel
)

class LocationMstModel(LocationMstBaseModel):
    class Meta:
        verbose_name="location Table"
        db_table="location_Mst"
    