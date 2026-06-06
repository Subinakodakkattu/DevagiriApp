from django.db import models

class Student(models.Model):

    name=models.CharField(max_length=100)
    age=models.IntegerField()
    batch=models.CharField(max_length=100)
    place=models.CharField(max_length=100)


    
    