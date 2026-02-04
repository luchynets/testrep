from rest_framework import serializers

from .models import Book

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ('first_name', 'last_name', 'phone_number', 'persons', 'price', 'rooms', 'check_in', 'check_out')