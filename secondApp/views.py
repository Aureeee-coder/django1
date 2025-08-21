from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def despedida(request):
    return HttpResponse("<h2>Adios primera app y... hola segunda app!</h2>")