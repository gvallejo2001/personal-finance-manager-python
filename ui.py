"""
Módulo para la interfaz de usuario y menú principal.
"""

from operations import registrar_ingreso, registrar_gasto
from reports import (
    ver_historial,
    ver_resumen,
    gastos_por_categoria,
    porcentaje_por_categoria
)
from storage import cargar_datos


def mostrar_menu():
    """Muestra el menú principal."""
    print("\n=== GESTOR DE FINANZAS PERSONALES ===")
    print("1. Registrar ingreso")
    print("2. Registrar gasto")
    print("3. Ver historial")
    print("4. Ver resumen financiero")
    print("5. Ver gastos por categoría")
    print("6. Ver porcentaje por categoría")
    print("7. Salir")


def procesar_opcion(opcion, movimientos):
    """Procesa la opción seleccionada por el usuario."""
    opciones = {
        "1": registrar_ingreso,
        "2": registrar_gasto,
        "3": ver_historial,
        "4": ver_resumen,
        "5": gastos_por_categoria,
        "6": porcentaje_por_categoria,
    }

    if opcion in opciones:
        opciones[opcion](movimientos)
        return True
    elif opcion == "7":
        print("Gracias por usar el sistema.")
        return False
    else:
        print("Opción no válida.")
        return True


def ejecutar():
    """Ejecuta el menú principal de forma interactiva."""
    movimientos = cargar_datos()
    activo = True

    while activo:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        activo = procesar_opcion(opcion, movimientos)
