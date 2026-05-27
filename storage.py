"""
Módulo para manejo de persistencia de datos.
"""

import json
from models import Movimiento

ARCHIVO = "finanzas.json"


def cargar_datos():
    """Carga los movimientos desde el archivo JSON."""
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
            return [Movimiento.from_dict(mov) for mov in datos]
    except FileNotFoundError:
        return []


def guardar_datos(movimientos):
    """Guarda los movimientos en el archivo JSON."""
    datos = [mov.to_dict() for mov in movimientos]
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)
