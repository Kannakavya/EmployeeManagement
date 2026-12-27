
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import IntegrityError
from django.utils import timezone
from django.db.models import Q
from .models import EmployeeDetail


# HOME PAGE
def home(request):
    return render(request, 'employee/home.html')


# CREATE - Register Employee
def register_employee(request):

    if request.method == 'POST':

        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        email = request.POST.get('email', '').strip()

        phone = request.POST.get('phone') or None
        gender = request.POST.get('gender') or None
        department = request.POST.get('department') or None
        designation = request.POST.get('designation') or None
        salary = request.POST.get('salary') or None
        address = request.POST.get('address') or None

        if not first_name or not last_name or not email:
            messages.error(request, "Please fill all required fields.")
            return render(request, 'employee/register.html')

        try:
            EmployeeDetail.objects.create(
                first_name=first_name,
                last_name=last_name,
                email=email,
                phone=phone,
                gender=gender,
                department=department,
                designation=designation,
                salary=salary,
                address=address,
                created_at=timezone.now()
            )

            messages.success(request, "Employee registered successfully!")
            return redirect('employee_list')

        except IntegrityError:
            messages.error(
                request,
                "Email already exists or database constraint error."
            )

    return render(request, 'employee/register.html')


# READ - Display All Employees with Search
def employee_list(request):

    search_query = request.GET.get('search', '')

    employees = EmployeeDetail.objects.all()

    if search_query:
        employees = employees.filter(
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(department__icontains=search_query)
    )


    employees = employees.order_by('emp_id')

    return render(
        request,
        'employee/employee_list.html',
        {
            'employees': employees,
            'search_query': search_query
        }
    )

# UPDATE - Edit Employee
def update_employee(request, emp_id):

    employee = get_object_or_404(
        EmployeeDetail,
        emp_id=emp_id
    )

    if request.method == 'POST':

        employee.first_name = request.POST.get('first_name')
        employee.last_name = request.POST.get('last_name')
        employee.email = request.POST.get('email')

        employee.phone = request.POST.get('phone') or None
        employee.gender = request.POST.get('gender') or None
        employee.department = request.POST.get('department') or None
        employee.designation = request.POST.get('designation') or None
        employee.salary = request.POST.get('salary') or None
        employee.address = request.POST.get('address') or None

        try:
            employee.save()
            messages.success(request, "Employee updated successfully!")
            return redirect('employee_list')

        except IntegrityError:
            messages.error(
                request,
                "Email already exists or database constraint error."
            )

    return render(
        request,
        'employee/update.html',
        {'employee': employee}
    )


# DELETE - Remove Employee
def delete_employee(request, emp_id):

    employee = get_object_or_404(
        EmployeeDetail,
        emp_id=emp_id
    )

    if request.method == 'POST':

        employee.delete()
        messages.success(request, "Employee deleted successfully!")

        return redirect('employee_list')

    return render(
        request,
        'employee/delete.html',
        {'employee': employee}
    )
