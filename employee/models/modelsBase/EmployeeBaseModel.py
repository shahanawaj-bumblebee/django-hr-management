from django.db import models
from django.core.validators import RegexValidator


class BaseModel(models.Model):
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract=True
    
    

class DepartmentMstBaseModel(BaseModel):
    department_name = models.CharField(max_length=100, unique=True)
    department_code = models.CharField(max_length=25, unique=True)
    
    class Meta:
        abstract = True
        
        
#-----------------------------------------

class DesignationMstBaseModel(BaseModel):
    designation_name = models.CharField(max_length=100, unique=True)
    designation_code = models.CharField(max_length=25, unique=True)
    
    class Meta:
        abstract = True
        
        
#-----------------------------------        

class LocationMstBaseModel(BaseModel):
    location_name = models.CharField(max_length=100)
    city = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    country = models.CharField(max_length=50)
    
    class Meta:
        abstract = True
        
        
#------------------------------------------------

class EmployeeBaseModel(BaseModel):
    employee_code = models.CharField(max_length=100,unique=True)
    employee_name = models.CharField(max_length=100)  
    first_name = models.CharField(max_length=100)
    last_name =  models.CharField(max_length=100,blank=True,null=True)
    email = models.EmailField(unique=True,blank=True,null=True)
    mobile_number = models.CharField(max_length=10,validators=[RegexValidator(r'^\d{10}$',
                'Enter valid 10 digit mobile number')])
    salary = models.DecimalField(max_digits=25, decimal_places=3)
    joining_date = models.DateField()
    
    
    class Meta:
        abstract = True
        
        
        
#-------------------------------------------
        
class EmployeeAddressBaseModel(BaseModel):
    ADDRESS_CHOICES =[
        ('CURRENT','CURRENT'),
        ('PERMANENT','PERMANENT'),  
    ]        
    
    
    address_type = models.CharField(max_length=50,choices=ADDRESS_CHOICES)
    address_line_1 = models.CharField(max_length=100)
    address_line_2 = models.CharField(max_length=100,blank=True,null=True)
    city = models.CharField(max_length=20)
    state = models.CharField(max_length=20)
    pincode = models.CharField(max_length=6,blank=True,null=True)
    country = models.CharField(max_length=20)
    
    class Meta:
        abstract = True
    
    
    
     
       
            
        
        
        
    
    
    