"""
Módulo para operaciones de registro de movimientos.
"""

from models import Movimiento
from storage import guardar_datos

# Categorías predefinidas para seleccionar al registrar un gasto
CATEGORIAS_PREDEFINIDAS = [

    "Transportation",
    "Housing",
    "Services",
    "Leisure",
    "Health",
    "Education",
    "Savings",
    "Personal",
    "Other",
]


def registrar_ingreso(movimientos):
    """Registra un nuevo ingreso."""
    descripcion = input("Descripción: ")
    monto = float(input("Monto: "))

    movimiento = Movimiento(
        tipo="ingreso",
        descripcion=descripcion,
        monto=monto
    )

    movimientos.append(movimiento)
    guardar_datos(movimientos)
    print("Ingreso registrado correctamente.")


def registrar_gasto(movimientos):
    """Registra un nuevo gasto."""
    descripcion = input("Descripción: ")

    # Mostrar opciones de categoría
    print("Seleccione una categoría:")
    for i, cat in enumerate(CATEGORIAS_PREDEFINIDAS, start=1):
        print(f"{i}. {cat}")
    print("0. Otra (ingresar manualmente)")

    while True:
        elec = input("Ingrese el número de la categoría: ")
        if elec.isdigit():
            elec_num = int(elec)
            if elec_num == 0:
                categoria = input("Ingrese la categoría: ").strip()
                if categoria:
                    break
                else:
                    print("Categoría no puede estar vacía.")
            elif 1 <= elec_num <= len(CATEGORIAS_PREDEFINIDAS):
                categoria = CATEGORIAS_PREDEFINIDAS[elec_num - 1]
                break
            else:
                print("Opción no válida. Intente nuevamente.")
        else:
            print("Ingrese un número válido.")

    while True:
        try:
            monto = float(input("Monto: "))
            break
        except ValueError:
            print("Ingrese un monto numérico válido.")

    movimiento = Movimiento(
        tipo="gasto",
        descripcion=descripcion,
        monto=monto,
        categoria=categoria
    )

    movimientos.append(movimiento)
    guardar_datos(movimientos)
    print("Gasto registrado correctamente.")
