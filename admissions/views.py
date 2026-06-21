from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.





def home(request):
    return render(request, 'index.html')


def login(request):
    value = {"name":"ANIL", "age":25, "city":"Hyderabad"}
    return render(request, 'login.html',value)

def admissionReport(request):
    return render(request, 'admission_report.html')  


def products(request):
    # return HttpResponse("This is products Page")
    return render(request, 'products.html')

def services(request):
    return render(request, 'services.html')
