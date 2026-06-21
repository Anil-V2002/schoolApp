from django.db import models

# Create your models here.

class profile(models.Model):
    stu_name = models.CharField(max_length=100)
    stu_class = models.CharField(max_length=14, unique=True)
    stu_code = models.CharField(max_length=30, unique=True)


    
    class Meta:
        verbose_name = 'profile'
        verbose_name_plural = 'profiles'
    
