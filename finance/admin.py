from django.contrib import admin
from .models import Feedue

class Feedueadmin(admin.ModelAdmin):
    list_display = ('id','stu_name', 'stu_class','fee_due')

admin.site.register(Feedue,Feedueadmin)