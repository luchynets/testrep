from django.conf.urls import url
from . import views


urlpatterns = [
    url(r'^$', views.index, name = "main"),
    url(r'^hotel$', views.hotel, name = "hotel"),
    url(r'^restaurant$', views.restaurant, name = "restaurant"),
    url(r'^book$', views.book, name = "book")
]