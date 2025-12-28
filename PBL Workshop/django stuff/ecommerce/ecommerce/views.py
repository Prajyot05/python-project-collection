from django.http import HttpResponse
from django.shortcuts import render

def hello(request):
    return HttpResponse("<h1>Hello World!</h1>")

def home(request):
    return render(request, "home.html")

def addProduct(request):
    return render(request, 'addProduct.html')