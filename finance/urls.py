from django.urls import path




from finance.views import feeCollections, feeDueReport, feeCollectionReport

urlpatterns = [
   



    path('feeCollections/', feeCollections),
    path('feeDueReport/', feeDueReport),
    path('feeCollectionReport/', feeCollectionReport),
]