from django.shortcuts import render
from django.http import HttpResponse

def show(request): 
    return HttpResponse("<h1> This is my first django project...<h1>")