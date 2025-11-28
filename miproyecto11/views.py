from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def primeraVista (request):
    return render(request, 'contacto.html')
def segundaVista (request):
    return render(request, 'home.html')





