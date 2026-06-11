from django.db import models

class Booking(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    vehicle_model = models.CharField(max_length=100)
    vehicle_number = models.CharField(max_length=20)
    service_type = models.CharField(max_length=50)
    booking_date = models.DateField()

    def __str__(self):
        return self.name
