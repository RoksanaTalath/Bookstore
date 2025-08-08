from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def index(request):
    return render(request,"index.html")
def login(request):
    return render(request,"login.html")
def register(request):
    return render(request,"register.html")
def bookviewpage(request):
    return render(request,"bookviewpage.html")
def cart(request):
    return render(request,"cart.html")
def checkout(request):
    return render(request,"checkout.html")
def history(request):
    return render(request,"history.html")




# Create your views here.
