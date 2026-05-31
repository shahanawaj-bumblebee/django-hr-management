from django.core.exceptions import ValidationError
from employee.models.department_mst_model import DepartmentMstModel
from employee.models.designation_mst_model import DesignationMstModel
from employee.models.location_mst_model import LocationMstModel
from employee.models.employee_model import EmployeeDtl

class EmployeeValidator:
    @staticmethod
    def validate_mobile_number(mobile_number):
        if not mobile_number.isdigit():
            raise ValidationError({
                "mobile_number": "Mobile number must contain digits only."
            })
        if len(mobile_number)!= 10:
            raise ValidationError({
                "mobile_number": "Mobile number must be 10 digits."
            })


    @staticmethod
    def validate_salary(salary):
        if salary <= 0:
            raise ValidationError({
                "salary": "Salary must be greater than 0."
            })

    @staticmethod
    def validate_department(department_id):
        department = DepartmentMstModel.objects.filter(id=department_id,is_active=True).first()
        if not department:
            raise ValidationError({
                "department_id": "Department does not exist or is inactive."
            })
        return department

    @staticmethod
    def validate_designation(designation_id):
        designation = DesignationMstModel.objects.filter(id=designation_id,is_active=True).first()
        if not designation:
            raise ValidationError({
                "designation_id": "Designation does not exist or is inactive."
            })
        return designation

    @staticmethod
    def validate_location(location_id):
        location = LocationMstModel.objects.filter(id=location_id,is_active=True).first()
        if not location:
            raise ValidationError({
                "location_id": "Location does not exist or is inactive."
            })
        return location

    @staticmethod
    def validate_manager(manager_id):
        if manager_id is None:
            return None
        manager = EmployeeDtl.objects.filter(id=manager_id,is_active=True).first()
        if not manager:
            raise ValidationError({
                "manager_id": "Manager does not exist or is inactive."
            })
        return manager

    @staticmethod
    def validate_self_manager(employee_id, manager_id):
        if manager_id is not None and employee_id == manager_id:
            raise ValidationError({
                "manager_id": "Employee cannot be their own manager."
            })