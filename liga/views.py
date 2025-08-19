from django.shortcuts import render
from .models import Equipo, Jugador, Estadio

def home(request):
    return render(request, "home.html")

def lista_equipos(request):
    equipos = Equipo.objects.all()
    return render(request, "equipos.html", {"equipos": equipos})

def lista_jugadores(request):
    jugadores = Jugador.objects.all()
    return render(request, "jugadores.html", {"jugadores": jugadores})

def lista_estadios(request):
    estadios = Estadio.objects.all()
    return render(request, "estadios.html", {"estadios": estadios})
