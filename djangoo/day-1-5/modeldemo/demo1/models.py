from django.db import models
from django.utils import timezone
# Create your models here.
class DepartmentChoice(models.TextChoices):
    HR = 'HR','HR'
    IT = 'IT','IT'
    Finance = 'Finance','Finance'
    Sales = 'Sales','Sales'



class Employee(models.Model):
    Name = models.CharField(max_length=100)
    Email = models.EmailField(unique=True)
    Department = models.CharField(
        choices = DepartmentChoice.choices,
        max_length=10,
    )
    Salary = models.DecimalField(max_digits=12,decimal_places=2)
    Joiningdate= models.DateField()
    Phone = models.CharField(null=True,blank=True,max_length=20)
    is_active = models.BooleanField(default=True)
    Created_on = models.DateField(default=timezone.now)

    def __str__(self):
        return f"{self.name} {self.Department}"

