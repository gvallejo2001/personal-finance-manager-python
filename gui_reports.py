"""
Módulo con funciones para mostrar reportes en la GUI.
"""

import tkinter as tk
from tkinter import ttk


def mostrar_historial_en_tree(tree, movimientos):
    """Carga el historial de movimientos en un Treeview."""
    # Limpia el árbol
    for item in tree.get_children():
        tree.delete(item)
    
    if not movimientos:
        return
    
    # Agrega los movimientos
    for i, mov in enumerate(movimientos):
        if mov.tipo == "ingreso":
            tipo_str = "[INCOME]"
            values = (i+1, tipo_str, mov.descripcion, "-", f"${mov.monto:.2f}")
        else:
            tipo_str = "[EXPENSE]"
            values = (i+1, tipo_str, mov.descripcion, mov.categoria, f"${mov.monto:.2f}")
        
        tree.insert("", "end", values=values)


def calcular_resumen(movimientos):
    """Calcula el resumen financiero."""
    ingresos = 0
    gastos = 0
    
    for mov in movimientos:
        if mov.tipo == "ingreso":
            ingresos += mov.monto
        else:
            gastos += mov.monto
    
    balance = ingresos - gastos
    return ingresos, gastos, balance


def obtener_gastos_por_categoria(movimientos):
    """Obtiene los gastos agrupados por categoría."""
    categorias = {}
    
    for mov in movimientos:
        if mov.tipo == "gasto" and mov.categoria:
            if mov.categoria not in categorias:
                categorias[mov.categoria] = 0
            categorias[mov.categoria] += mov.monto
    
    return categorias


def obtener_porcentaje_por_categoria(movimientos):
    """Obtiene el porcentaje de gastos por categoría."""
    categorias = obtener_gastos_por_categoria(movimientos)
    total_gastos = sum(categorias.values()) if categorias else 0
    
    if total_gastos == 0:
        return {}
    
    porcentajes = {cat: (monto/total_gastos)*100 for cat, monto in categorias.items()}
    return porcentajes
