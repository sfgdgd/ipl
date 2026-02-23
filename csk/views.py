from django.shortcuts import render
from django.http import HttpResponse

def captain(request):
    return HttpResponse('<h1>MSDHONI is the captain of Csk</h1>')

def vicecaptain(request):
    return HttpResponse('<h1>Suresh Raina is the vicecaptain of Csk</h1>')
