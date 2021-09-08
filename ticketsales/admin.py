from django.contrib import admin
from django.db import models
from ticketsales.models import concertModel
from ticketsales.models import locationModel
from ticketsales.models import timeModel
from ticketsales.models import profileModel
from ticketsales.models import ticketModel
# Register your models here.
admin.site.register(concertModel)
admin.site.register(locationModel)
admin.site.register(profileModel)
admin.site.register(timeModel)
admin.site.register(ticketModel)