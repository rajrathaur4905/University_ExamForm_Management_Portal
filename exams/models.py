from django.db import models
from django.contrib.auth.models import User


# Create your models here.

class ExamForm(models.Model):
    student = models.ForeignKey(User,on_delete=models.CASCADE)
    full_name = models.CharField(max_length=150)
    course = models.CharField(max_length=100)
    year = models.IntegerField()
    address = models.CharField(max_length=255)
    phone_number = models.IntegerField()

    def __str__(self):
        return f"{self.full_name} - {self.course}" 
