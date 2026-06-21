from django.urls import path
from pro_files.views import *

urlpatterns = [
    path('profile/', profiles, name = 'profiles'),

]   