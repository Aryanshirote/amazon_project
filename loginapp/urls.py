from django.urls import path
from django.contrib import admin
from loginapp import views
from loginapp.views import * 

urlpatterns = [
    path("",views.login, name="login"),
    path("login/", login, name="login"),

]


