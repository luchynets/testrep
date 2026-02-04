from django.db import models

# Create your models here.
class Book(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    phone_number = models.CharField(max_length=20)
    price = models.IntegerField()
    persons = models.IntegerField()
    rooms = models.CharField(max_length=30)
    check_in = models.DateField()
    check_out = models.DateField()