from django.db import models

# Create your models here.

class Admission(models.Model):
    std_name = models.CharField(max_length=100)
    std_fname = models.CharField(max_length=100)
    std_mname = models.CharField(max_length=100)
    std_dob = models.DateField()
    join_date = models.DateField()
    std_class = models.CharField(max_length=14, unique=True)
    fee = models.PositiveIntegerField()


    
    class Meta:
        verbose_name = 'Admission'
        verbose_name_plural = 'Admissions'
    
