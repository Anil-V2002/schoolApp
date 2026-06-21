from django.shortcuts import render

# Create your views here.


def feeCollections(request):
    return render(request, 'finance/feeCollection.html')


def feeDueReport(request):
    return render(request, 'finance/feeduereport.html')


def feeCollectionReport(request):
    return render(request, 'finance/feecollectionreport.html')
