from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def transport(request):
    # return HttpResponse("This is transport route page")
    return render(request, 'transport.html')

