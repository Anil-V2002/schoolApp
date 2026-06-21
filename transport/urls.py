from django.urls import path





from transport.views import *

urlpatterns = [
   



    path('transport/', transport, name = 'transport'),
]