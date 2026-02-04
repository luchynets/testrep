from django import forms
from .models import Review
from AppApi.models import Book


class ReviewForm(forms.ModelForm):

    class Meta:
        model = Review
        fields = ()