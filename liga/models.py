from django.db import models

class Estadio(models.Model):
    nombre = models.CharField(max_length=100)
    aforo = models.IntegerField()
    tamano_caja = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre


class Equipo(models.Model):
    nombre = models.CharField(max_length=100)
    sede = models.CharField(max_length=100)
    propietario = models.CharField(max_length=100)
    estadio = models.OneToOneField(Estadio, on_delete=models.CASCADE, related_name="equipo")

    def __str__(self):
        return self.nombre


class Jugador(models.Model):
    nombre = models.CharField(max_length=100)
    numero = models.IntegerField()
    posicion = models.CharField(max_length=50)
    equipo = models.ForeignKey(Equipo, on_delete=models.CASCADE, related_name="jugadores")

    def __str__(self):
        return f"{self.nombre} - {self.posicion}"
