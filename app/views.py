from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def odia(request):
    return HttpResponse('Watch odia movies')

def hindi(request):
    return HttpResponse('<h1><marquee>Watch hindi movies</marquee></h1>')