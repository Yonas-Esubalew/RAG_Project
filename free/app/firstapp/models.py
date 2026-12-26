from django.db import models

# Create your models here.
class MenuItem(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.IntegerField()
    category = models.CharField(max_length=255, default='Main')
    

    def __str__(self):
        return self.name

class Reservation(models.Model):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    date = models.DateField()
    time = models.TimeField()
    guest_count = models.IntegerField() 
    reservation_time = models.DateTimeField(auto_now_add=True)
    comments = models.CharField(max_length=1000, blank=True, null=True)   