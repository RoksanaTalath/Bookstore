from django.urls import path
from . import views

urlpatterns = [
    path("index/",views.index),
    #localhost:8000/Todo/login
    path("login/",views.login),
    path("register/",views.register),
    #path("home/",views.home)
    path("history/",views.history),
    path("cart/",views.cart),
    path("bookviewpage/",views.bookviewpage),
    path("checkout/",views.checkout)

]