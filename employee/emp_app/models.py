from django.db import models

# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length=100)
    emp_id=models.IntegerField(primary_key=True)
    email = models.EmailField(max_length=100,unique=True)
    phone = models.CharField(max_length=15)
    address = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    emp_type = models.CharField(max_length=100)
    salary = models.IntegerField()
