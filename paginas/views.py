from django.shortcuts import render
from django.http import HttpResponse


def vista_inicio(request):
    return HttpResponse("¡Hola desde Docker!")

