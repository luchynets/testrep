from django.shortcuts import render, redirect
from .models import Review
from datetime import datetime
from random import choice
from .forms import ReviewForm

import requests
import ast
from datetime import datetime


phrases = ['Залишайтесь щасливими з нами', 'У нас затишно, як у дома', 'Скуштуйте нашої смачної кухні', 'Насолоджуйтесь прекрасними краєвидами', 'Подорожуйте в Карпатах разом з нами']
# Залишайтесь щасливими з нами - головна фраза

# Create your views here.
def index(request):
    reviews = Review.objects.all()
    plus_stars, minus_stars = [], []

    for star in reviews:
        plus_stars.append(range(int(star.stars)))
        minus_stars.append(range(5 - int(star.stars)))

    if request.method == "POST":
        if request.POST.get('lux') == '':
            return redirect('/hotel#lux')
        elif request.POST.get('quitelux') == '':
            return redirect('/hotel#quitelux')
        elif request.POST.get('standart') == '':
            return redirect('/hotel#standart')

        if request.POST.get('addreview') == '':
            form = ReviewForm(request.POST)
            if form.is_valid():
                post = form.save(commit=False)
                post.first_name = request.POST.get('first_name')
                post.last_name = request.POST.get('last_name')
                post.comment = request.POST.get('comment')
                post.stars = request.POST.get('rating')
                post.date = datetime.now().strftime('%Y-%m-%d')
                post.save()
                return redirect('/')
    else:
        if request.GET.get('tobook') == '':
            return redirect(f"/book?check_in={request.GET.get('check-in')}&check_out={request.GET.get('check-out')}&persons={request.GET.get('persons')}")
        form = ReviewForm()

    return render(request, 'MainGirka/index.html', {'reviews': reviews, 'count': len(reviews), 'plus': plus_stars, 'minus': minus_stars, 'min_date': datetime.now().strftime('%Y-%m-%d'), 'phrase': choice(phrases)})

def hotel(request):
    if request.method == "GET":
        if request.GET.get('tobook') == '':
            return redirect(f"/book?check_in={request.GET.get('check-in')}&check_out={request.GET.get('check-out')}&persons={request.GET.get('persons')}")
    else:
        return redirect(f"/book?roomtype={request.POST.get('book')}")
    return render(request, 'MainGirka/hotel.html', {'min_date': datetime.now().strftime('%Y-%m-%d'), 'phrase': choice(phrases)})

def restaurant(request):
    if request.method == "GET":
        if request.GET.get('tobook') == '':
            return redirect(f"/book?check_in={request.GET.get('check-in')}&check_out={request.GET.get('check-out')}&persons={request.GET.get('persons')}")
    return render(request, 'MainGirka/restaurant.html', {'min_date': datetime.now().strftime('%Y-%m-%d'), 'phrase': choice(phrases)})

def book(request):
    if request.method == "POST":
        data = {
            'token': '12092gir891Ka%$',
            'book':{
                'first_name': request.POST.get('first_name'), 
                'last_name': request.POST.get('last_name'),
                'phone_number': request.POST.get('phone'), 
                'persons': request.POST.get('people'),
                'rooms': request.POST.get('room'), 
                'check_in': request.POST.get('check-in'), 
                'check_out': request.POST.get('check-out')
            }    
        }
        r = requests.post('http://127.0.0.1:8000/api/', json = data)
        print(r.text)
        try:
            return render(request, 'MainGirka/book.html', ast.literal_eval(r.text))
        except SyntaxError:
            return render(request, 'MainGirka/book.html')

    return render(request, 'MainGirka/book.html', {'status': '', 'check_in': request.GET.get('check_in'), 'room_type': request.GET.get('roomtype'), 'check_out': request.GET.get('check_out'), 'persons': request.GET.get('persons')})