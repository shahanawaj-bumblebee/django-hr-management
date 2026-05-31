from django.urls import path, include

urlpatterns = [
    path('',include('employee.urls.department_urls')),
    path('',include('employee.urls.designation_urls')),
    path('',include('employee.urls.location_urls')),
    path('',include('employee.urls.employee_urls')),
    path('',include('employee.urls.address_urls')),
]