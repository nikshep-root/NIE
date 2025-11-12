from django.shortcuts import render
from django.http import HttpResponse  # ← Added this import

# Create your views here.
def display(request):
    return HttpResponse("<h1>This is my Project</h1>")

def show(request):
    return HttpResponse("<h3>This is project3 folder</h3>")
