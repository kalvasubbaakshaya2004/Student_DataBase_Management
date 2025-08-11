from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=30)
    rollnum=models.CharField(max_length=30)
    age=models.IntegerField()
    mobile=models.CharField(max_length=30)
    email=models.EmailField(max_length=30)
    address=models.CharField(max_length=30)
    def __str__(self):
        return self.name+" "+self.email 
# Create your models here.
class Register(models.Model):
    genders=[('Male','Male'),('Female','Female')]
    branches=[('CSE','CSE'),('ECE','ECE'),('IT','IT'),('EEE','EEE')]
    name=models.CharField(max_length=30)
    mobile_no=models.CharField(max_length=10)
    age=models.IntegerField()
    gender=models.CharField(max_length=10,choices=genders)
    branch=models.CharField(max_length=10,choices=branches)
class Profile(models.Model):
    name=models.CharField(max_length=30)
    image=models.ImageField(upload_to="profiles/")
