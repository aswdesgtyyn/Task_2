from django.db import models
from django.db.models import Q

class Destination(models.TextChoices):
    DEL = "Delhi", "Delhi"
    JPR = "Jaipur", "Jaipur"

class Capacity(models.IntegerChoices):
    zero = 0, "No Passengers"
    one = 1, "1 Passenger"
    two = 2, "2 Passengers"
    three = 3, "3 Passengers"
    four = 4, "4 Passengers"


class Cab(models.Model):
    total_capacity = models.PositiveSmallIntegerField(choices=Capacity.choices)
    students = models.JSONField(default=list, blank=True)
    occupied = models.PositiveIntegerField(default=Capacity.zero, choices=Capacity.choices)
    destination = models.CharField(choices=Destination.choices, max_length= 10)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=~Q(total_capacity=Capacity.zero),
                name="total_capacity_can_not_be_0"
            ),
        ]


