from django.db import models

class EmployeeDetail(models.Model):

    emp_id = models.BigAutoField(primary_key=True)

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(max_length=254, unique=True)

    phone = models.CharField(max_length=15, null=True, blank=True)
    gender = models.CharField(max_length=10, null=True, blank=True)
    department = models.CharField(max_length=50, null=True, blank=True)
    designation = models.CharField(max_length=50, null=True, blank=True)

    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    address = models.CharField(max_length=255, null=True, blank=True)

    created_at = models.DateTimeField()

    class Meta:
        db_table = 'employees'
        managed = False

    def __str__(self):
        return self.first_name