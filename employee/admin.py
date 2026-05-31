from django.contrib import admin
from .models import EmployeeDtl
from .models import LocationMstModel
from .models import DepartmentMstModel
from .models import DesignationMstModel
from .models import EmployeeAddressModel


admin.site.register(EmployeeDtl)
admin.site.register(LocationMstModel)
admin.site.register(DepartmentMstModel)
admin.site.register(DesignationMstModel)
admin.site.register(EmployeeAddressModel)