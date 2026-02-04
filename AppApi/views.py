from tabnanny import check
from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView

from django.http import HttpResponseForbidden

from .serializers import BookSerializer
from .models import Book
from datetime import datetime
import math


class Books_Api(APIView):
    def get(self, request):
        token = request.GET.get('token')

        if token == '12092gir891Ka%$':
            book = Book.objects.all()
            book_res = BookSerializer(book, many=True)
            return Response({'books': book_res.data})

        return HttpResponseForbidden()

    def post(self, request):
        data = request.data
		
        if data['token'] == '12092gir891Ka%$':
            room_type = data.get("book")['rooms']
            if room_type == 'lux':
                room = f'Люкс (К-ть кімнат: {math.ceil(int(data.get("book")["persons"])/2)})'
                price = (datetime.strptime(data.get("book")['check_out'], '%Y-%m-%d') - datetime.strptime(data.get("book")['check_in'], '%Y-%m-%d')).days * (math.ceil(int(data.get("book")["persons"])/2)) * 700
            elif room_type == 'quitelux':
                room = f'Напівлюкс (К-ть кімнат: {math.ceil(int(data.get("book")["persons"])/4)})'
                price = (datetime.strptime(data.get("book")['check_out'], '%Y-%m-%d') - datetime.strptime(data.get("book")['check_in'], '%Y-%m-%d')).days * (math.ceil(int(data.get("book")["persons"])/4)) * 500
            else:
                room = f'Стандартний (К-ть кімнат: {math.ceil(int(data.get("book")["persons"])/4)})'
                price = (datetime.strptime(data.get("book")['check_out'], '%Y-%m-%d') - datetime.strptime(data.get("book")['check_in'], '%Y-%m-%d')).days * (math.ceil(int(data.get("book")["persons"])/4)) * 400

            res_book = Book.objects.create(
                first_name = data.get("book")['first_name'], 
                last_name = data.get("book")['last_name'], 
                phone_number = data.get("book")['phone_number'], 
                price = price,
                persons = data.get("book")['persons'],
                rooms = room, 
                check_in = data.get("book")['check_in'],
                check_out = data.get("book")['check_out']
            )

        if res_book:
            return Response({'status': 'Succes!'})
        return Response({'status': 'Error'})