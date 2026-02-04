from django.conf.urls import url
from .views import Book, Books_Api


urlpatterns = [
    url('^$', Books_Api.as_view(), name="books")
]