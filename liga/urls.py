from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("equipos/", views.lista_equipos, name="lista_equipos"),
    path("jugadores/", views.lista_jugadores, name="lista_jugadores"),
    path("estadios/", views.lista_estadios, name="lista_estadios"),
    path("consultas/", views.consultas, name="consultas"),

]
