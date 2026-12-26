from django.db import models

class Cab(models.Model):
    total_capacity = models.PositiveSmallIntegerField(choices=[1,2,3,4])
    students = []
    occupied = 0
    destination = models.CharField(choices=['Delhi', 'Jaipur'])


