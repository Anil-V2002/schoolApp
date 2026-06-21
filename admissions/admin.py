from django.contrib import admin
from .models import Admission

class AdmissionAdmin(admin.ModelAdmin):
    list_display = ('id','std_name', 'std_fname','std_mname','join_date','std_class','fee')

admin.site.register(Admission,AdmissionAdmin)