from employee.validators import EmployeeValidator


class EmployeeService:
    @staticmethod
    def create_employee(data):
        EmployeeValidator.validate_mobile_number(data.get("mobile_number"))
        EmployeeValidator.validate_salary(data.get("salary"))
        EmployeeValidator.validate_department(data.get("department_id"))
        EmployeeValidator.validate_designation(data.get("designation_id"))
        EmployeeValidator.validate_location(data.get("location_id"))
        EmployeeValidator.validate_manager(data.get("manager_id"))
        return "All validations passed"