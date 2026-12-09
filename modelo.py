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

class Perro(Mascota):
    tipo = "Perro"

    def recomendacion(self):
        return "Perro: recuerde las vacunas contra parvovirus y moquillo."


class Gato(Mascota):
    tipo = "Gato"

    def recomendacion(self):
        return "Gato: recuerde la vacuna triple felina."


def crear(d):
    clases = {"Perro": Perro, "Gato": Gato, "Otro": Mascota}
    return clases[d[3]](d[0], d[1], d[2], d[4], d[5], d[6])


def guardar(lista):
    with open(RUTA, "w", encoding="utf-8") as archivo:
        json.dump([m.datos() for m in lista], archivo, ensure_ascii=False, indent=2)


def cargar():
    if not os.path.exists(RUTA):
        return []
    try:
        with open(RUTA, encoding="utf-8") as archivo:
            return [crear(d) for d in json.load(archivo)]
    except (ValueError, KeyError, IndexError, TypeError):
        os.replace(RUTA, RUTA + ".bak")
        return []

def validar(d):
    if "" in d:
        return "Complete todos los campos"
    if d[0].isdigit() or d[2].isdigit():
        return "El dueño y la mascota deben tener letras, no solo números"
    try:
        f1 = datetime.strptime(d[5], "%d/%m/%Y")
        f2 = datetime.strptime(d[6], "%d/%m/%Y")
    except ValueError:
        return "Las fechas deben ser reales y con formato dd/mm/aaaa (ejemplo: 03/12/2026)"
    if f2 <= f1:
        return "La próxima fecha debe ser posterior a la fecha de vacunación"
    return None