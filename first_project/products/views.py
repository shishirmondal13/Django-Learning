from django.shortcuts import render
from django.http import HttpResponse

def product_home(request):
    return HttpResponse("Welcome to Products Page!")
