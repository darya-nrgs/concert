from .views import concert_list_view
from .views import location_List_view
from .views import concert_Details_view
from django.urls import path
name="ticketsales"
urlpatterns = [
    path('concert/list',concert_list_view),
    path('location/list',location_List_view),
    path('concert/<int:concert_id>',concert_Details_view)
]

