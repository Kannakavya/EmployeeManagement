
from django.urls import path
from . import views


urlpatterns = [

    path('', views.home, name='home'),

    path('register/',
         views.register_employee,
         name='register'),

    path('employees/',
         views.employee_list,
         name='employee_list'),

    path('update/<int:emp_id>/',
         views.update_employee,
         name='update_employee'),

    path('delete/<int:emp_id>/',
         views.delete_employee,
         name='delete_employee'),

]

