from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User

PARTS =(
    ('T', 'Turbo'),
    ('P', 'Paint'),
    ('N', 'Nos'),
    ('E', 'Engine')
)

class Race(models.Model):
    date = models.DateField()
    race_type = models.CharField(max_length=100)
    duration = models.IntegerField(default=0)

    def __str__(self):
        return self.race_type

    def get_absolute_url(self):
        return reverse('race-detail', kwargs={'pk': self.id})

    class Meta:
        ordering = ['-date']

# Create your models here.
class Car(models.Model):
    make = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    wins = models.IntegerField()
    style_points = models.IntegerField()
    races = models.ManyToManyField(Race)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.model

    def get_absolute_url(self):
        return reverse('car-detail', kwargs={'car_id': self.id})


class Modifications(models.Model):
    date = models.DateField()
    part = models.CharField(
        max_length=1,
        choices=PARTS,
        default=PARTS[0][0]
        )
    price = models.IntegerField()

    car = models.ForeignKey(Car, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.get_part_display()} on {self.date}; it cost ${self.price}"

    class Meta:
        ordering = ['-date'] 


