import json
import os
from datetime import datetime

RUTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mascotas.json")


class Mascota:
    tipo = "Otro"

    def __init__(self, dueno, veterinario, nombre, vacuna, fecha, proxima):
        self.dueno = dueno
        self.veterinario = veterinario
        self.nombre = nombre
        self.vacuna = vacuna
        self.fecha = fecha
        self.proxima = proxima

    def recomendacion(self):
        return "Consulte al veterinario el calendario de vacunas."

    def datos(self):
        return [self.dueno, self.veterinario, self.nombre, self.tipo, self.vacuna, self.fecha, self.proxima]