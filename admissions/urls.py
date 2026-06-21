from django.urls import path


from admissions.views import *

urlpatterns = [

    path('', home, name='home'),    
    path('login/', login, name = 'login'),
    path('admreport/', admissionReport),
    path('products/', products, name= 'products'),
    path('services/', services, name= 'services'),    




    
]