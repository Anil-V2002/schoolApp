from django.contrib import admin
from .models import Transport
from .models import Route


class TransportAdmin(admin.ModelAdmin):
    list_display = ('id','stu_name', 'stu_class' ,'route', 'fees')

admin.site.register(Transport,TransportAdmin)


class RouteAdmin(admin.ModelAdmin):
    list_display = ('id', 'route_name', 'distance', 'price')

admin.site.register(Route, RouteAdmin)
