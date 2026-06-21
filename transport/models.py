from django.db import models

# Create your models here.

class Transport(models.Model):
    stu_name = models.CharField(max_length=100)
    stu_class = models.CharField(max_length=14, unique=True)
    route = models.CharField(max_length=100)
    fees = models.PositiveIntegerField()


    
    class Meta:
        verbose_name = 'Transport'
        verbose_name_plural = 'Transports'

class Route(models.Model):
    route_name = models.CharField(max_length=20)
    distance = models.PositiveIntegerField()
    price = models.PositiveIntegerField()





    class Meta:
        verbose_name = 'Route'
        verbose_name_plural = 'Routes'
