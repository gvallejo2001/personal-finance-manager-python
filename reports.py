"""
Módulo para generar reportes y consultas.
"""


def ver_historial(movimientos):
    """Muestra el historial de todos los movimientos."""
    if not movimientos:
        print("No hay movimientos registrados.")
        return

    print("\n=== HISTORIAL ===")
    for mov in movimientos:
        print(mov)


def ver_resumen(movimientos):
    """Muestra un resumen del estado financiero."""
    if not movimientos:
        print("No hay movimientos registrados.")
        return

    ingresos = 0
    gastos = 0

    for mov in movimientos:
        if mov.tipo == "ingreso":
            ingresos += mov.monto
        else:
            gastos += mov.monto

    balance = ingresos - gastos

    print("\n=== RESUMEN FINANCIERO ===")
    print(f"Total ingresos: ${ingresos:.2f}")
    print(f"Total gastos: ${gastos:.2f}")
    print(f"Balance actual: ${balance:.2f}")


def gastos_por_categoria(movimientos):
    """Muestra los gastos agrupados por categoría."""
    if not movimientos:
        print("No hay movimientos registrados.")
        return

    categorias = {}

    for mov in movimientos:
        if mov.tipo == "gasto" and mov.categoria:
            categoria = mov.categoria

            if categoria not in categorias:
                categorias[categoria] = 0

            categorias[categoria] += mov.monto

    print("\n=== GASTOS POR CATEGORÍA ===")

    if not categorias:
        print("No existen gastos registrados.")
        return

    for categoria, total in categorias.items():
        print(f"{categoria}: ${total:.2f}")


def porcentaje_por_categoria(movimientos):
    """Muestra el porcentaje de gastos por categoría."""
    if not movimientos:
        print("No hay movimientos registrados.")
        return

    categorias = {}
    total_gastos = 0

    for mov in movimientos:
        if mov.tipo == "gasto" and mov.categoria:
            total_gastos += mov.monto

            categoria = mov.categoria

            if categoria not in categorias:
                categorias[categoria] = 0

            categorias[categoria] += mov.monto

    if total_gastos == 0:
        print("No hay gastos registrados.")
        return

    print("\n=== PORCENTAJE DE GASTOS ===")

    for categoria, monto in categorias.items():
        porcentaje = (monto / total_gastos) * 100
        print(f"{categoria}: {porcentaje:.1f}%")
