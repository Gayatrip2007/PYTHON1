from django.shortcuts import render, get_object_or_404
from .models import Employee

# Display all employees
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'employee/employee_list.html', {
        'employees': employees
    })

# Display one employee's details
def employee_detail(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    return render(request, 'employee/employee_detail.html', {
        'employee': employee
    })