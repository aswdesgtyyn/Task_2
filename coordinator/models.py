from django.db import models

class Cab(models.Model):
    total_capacity = models.PositiveSmallIntegerField(choices=[1,2,3,4])
    students = models.JSONField(default=list, blank=True)
    occupied = models.PositiveIntegerField(default=0, choices=[1,2,3,4])
    destination = models.CharField(choices=['Delhi', 'Jaipur'])


