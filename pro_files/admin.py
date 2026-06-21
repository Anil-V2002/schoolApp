from django.contrib import admin
from .models import profile

class profilesAdmin(admin.ModelAdmin):
    list_display = ('id','stu_name', 'stu_class','stu_code')

admin.site.register(profile,profilesAdmin)