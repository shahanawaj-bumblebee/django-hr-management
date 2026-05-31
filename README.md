User Story: HR Management REST API using Django
Objective
 
Create a Django-based HR Management API where employees belong to departments, designations, and office locations.
 
 
1. department_mst
Column	Type
id	Auto Increment
department_name	String Unique
department_code	String Unique
is_active	Boolean
created_at	Datetime
updated_at	Datetime
 
2. designation_mst
Column	Type
id	Auto Increment
designation_name	String Unique
designation_code	String Unique
is_active	Boolean
created_at	Datetime
updated_at	Datetime
 
 
3. location_mst
Column	Type
id	Auto Increment
location_name	String
city	String
state	String
country	String
is_active	Boolean
created_at	Datetime
updated_at	Datetime
 
 
4. employee_dtl
Column	Type
id	Auto Increment
employee_code	String Unique
first_name	String
last_name	String
email	String Unique
mobile_number	String
salary	Decimal
joining_date	Date
department_id	FK → department_mst.id
designation_id	FK → designation_mst.id
location_id	FK → location_mst.id
manager_id	Self FK → employee_dtl.id
is_active	Boolean
created_at	Datetime
updated_at	Datetime
APIs to Implement
Master APIs
Department CRUD
POST /departments
GET /departments
GET /departments/{id}
PUT /departments/{id}
DELETE /departments/{id}
Designation CRUD
POST /designations
GET /designations
GET /designations/{id}
PUT /designations/{id}
DELETE /designations/{id}
Location CRUD
POST /locations
GET /locations
GET /locations/{id}
PUT /locations/{id}
DELETE /locations/{id}
Employee APIs
1. Create Employee
POST /employees
Request
{
  "employee_code": "EMP001",
  "first_name": "Rahul",
  "last_name": "Sharma",
  "email": "rahul.sharma@example.com",
  "mobile_number": "9876543210",
  "salary": 50000,
  "joining_date": "2026-05-26",
  "department_id": 1,
  "designation_id": 2,
  "location_id": 1,
  "manager_id": null,
  "is_active": true
}
Validations
employee_code must be unique.
email must be unique.
mobile_number must be 10 digits.
salary must be greater than 0.
department_id must exist and be active.
designation_id must exist and be active.
location_id must exist and be active.
manager_id must exist and be active if provided.
Employee cannot be their own manager.
2. Get Employee By ID
GET /employees/{id}
Response
{
  "id": 1,
  "employee_code": "EMP001",
  "first_name": "Rahul",
  "last_name": "Sharma",
  "email": "rahul.sharma@example.com",
  "mobile_number": "9876543210",
  "salary": 50000,
  "joining_date": "2026-05-26",
  "department": {
    "id": 1,
    "department_name": "Engineering"
  },
  "designation": {
    "id": 2,
    "designation_name": "Software Engineer"
  },
  "location": {
    "id": 1,
    "location_name": "Gurgaon Office",
    "city": "Gurgaon"
  },
  "manager": {
    "id": 5,
    "employee_code": "EMP005",
    "name": "Amit Verma"
  },
  "is_active": true
}
3. Get Employee List
GET /employees
Query Params
?page=1&page_size=10&department_id=1&designation_id=2&location_id=1&is_active=true&search=rahul
Features
Pagination
Search by employee name, email, employee code
Filter by department
Filter by designation
Filter by location
Filter by active/inactive status
Return FK details, not only IDs
4. Update Employee
PUT /employees/{id}
Requirement
 
Update employee basic details and FK mappings.
 
Validations:
 
Department/designation/location must exist and be active.
Manager must exist and be active.
Employee cannot be assigned as their own manager.
Duplicate email should not be allowed.
Duplicate employee code should not be allowed.
5. Delete Employee
DELETE /employees/{id}
Requirement
 
Soft delete only:
 
{
  "is_active": false
}
 
Before delete, validate:
 
If employee is assigned as manager to another active employee, do not allow delete.
 
Error message:
 
{
  "message": "Employee cannot be deleted because this employee is assigned as manager to active employees."
}
Bonus Complex Requirement
Employee Address Table
employee_address_dtl
Column	Type
id	Auto Increment
employee_id	FK → employee_dtl.id
address_type	String
address_line_1	String
address_line_2	String
city	String
state	String
pincode	String
country	String
is_active	Boolean
created_at	Datetime
updated_at	Datetime
 
Rules:
 
One employee can have multiple addresses.
Address type can be CURRENT or PERMANENT.
One employee should not have duplicate active address type.
