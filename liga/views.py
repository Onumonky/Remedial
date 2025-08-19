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


def consultas(request):
    equipo_id = request.GET.get("equipo")  # Recibimos desde HTML
    if equipo_id:
        equipo_id = int(equipo_id)
    else:
        equipo_id = 1  # Equipo por defecto

    context = {
        # Todos los equipos
        "equipos_nombres": Equipo.objects.values_list('nombre', flat=True),
        # Todos los propietarios (sin repetir)
        "propietarios_nombres": Equipo.objects.values_list('propietario', flat=True).distinct(),
        # Todos los jugadores
        "jugadores_nombres": Jugador.objects.values_list('nombre', flat=True),
        # Jugadores filtrados por el equipo seleccionado
        "jugadores_equipo": Jugador.objects.filter(equipo_id=equipo_id).values('nombre', 'numero'),
        "jugadores_equipo_detalle": Jugador.objects.filter(equipo_id=equipo_id).values('nombre', 'numero', 'posicion'),
        # Todos los estadios
        "estadios_info": Estadio.objects.values('nombre', 'aforo'),
        # Propietario y su estadio
        "propietarios_estadios": Equipo.objects.select_related('estadio').values('propietario', 'estadio__nombre'),
        # Para el dropdown
        "equipos": Equipo.objects.all(),
        "equipo_seleccionado": equipo_id,
    }
    return render(request, "consultas.html", context)
