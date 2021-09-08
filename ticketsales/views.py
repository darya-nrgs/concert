# from django.db import DefaultConnectionProxyc
import ticketsales
from django.http.response import HttpResponseBadRequest
from django.shortcuts import render
#from django.http import HttpResponse
from .models import concertModel
from .models import locationModel
# Create your views here.
# they are WebPages
def concert_list_view(request):
    concerts=concertModel.objects.all()

    context={

        "concertList":concerts,
        "concertcount":concerts.count(),
    }
    
    return render(request,"ticketsales/concertList.html",context)


def location_List_view(request):
    location=locationModel.objects.all()

    context={

        "locationList":location
    }
    return render(request,"ticketsales/locationList.html",context)

def concert_Details_view(request,concert_id):
    concertdetail=concertModel.objects.get(pk=concert_id)

    context={
        "concertdetail":concertdetail
    }
    return render(request,"ticketsales/concertDetails.html",context)