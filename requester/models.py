from django.db import models

class Student(models.Model):
    YEAR_CHOICES = [(y, str(y)) for y in range(2026, 2010, -1)]

    name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=10, unique=True, null=True)
    hostel = models.CharField(max_length=50, null=True)
    year = models.PositiveIntegerField(choices=YEAR_CHOICES)


class Request(models.Model):
    dest = models.CharField(max_length=20, choices=['Delhi', 'Jaipur'])
    time = models.TimeField()
    completed = models.BooleanField(default=False)

    


