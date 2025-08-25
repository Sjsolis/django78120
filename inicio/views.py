from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def inicio(request):
    return render(request,'inicio/inicio.html')

       
    
    ###return HttpResponse('<h1>Hola soy mi primera vista </h1>')###

    
