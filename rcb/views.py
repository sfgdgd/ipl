from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def captain(request):
    return HttpResponse('<h1>Virat Kohli is the captain</h1>')

def vicecaptain(request):
    return HttpResponse('<h1>Rajat Patidar is the vicecaptain</h1>')

