from django.db import models

# Create your models here.

class Feedue(models.Model):
    stu_name = models.CharField(max_length=100)
    stu_class = models.CharField(max_length=14, unique=True)
    fee_due = models.PositiveIntegerField()


    
    class Meta:
        verbose_name = 'Feedue'
        verbose_name_plural = 'Feedues'
    
