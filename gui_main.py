"""
Módulo principal de la interfaz gráfica.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from storage import cargar_datos, guardar_datos
from gui_dialogs import DialogoIngreso, DialogoGasto
from gui_reports import (
    mostrar_historial_en_tree,
    calcular_resumen,
    obtener_gastos_por_categoria,
    obtener_porcentaje_por_categoria
)


class AplicacionGUI:
    """Aplicación principal con interfaz gráfica."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Finance Manager")
        self.root.geometry("1000x600")
        self.root.minsize(800, 500)
        
        self.movimientos = cargar_datos()
        
        self._crear_interfaz()
        self._actualizar_datos()
    
    def _crear_interfaz(self):
        """Crea la interfaz principal."""
        # Barra de menú
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        menu_archivo = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Archive", menu=menu_archivo)
        menu_archivo.add_command(label="Exit", command=self.root.quit)
        
        # Frame superior con botones
        frame_botones = tk.Frame(self.root, bg="#f0f0f0", pady=10)
        frame_botones.pack(fill="x", padx=5)
        
        tk.Button(
            frame_botones,
            text="➕ Register Income",
            command=self.registrar_ingreso,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10, "bold"),
            width=20
        ).pack(side="left", padx=5)
        
        tk.Button(
            frame_botones,
            text="➖ Register Expense",
            command=self.registrar_gasto,
            bg="#f44336",
            fg="white",
            font=("Arial", 10, "bold"),
            width=20
        ).pack(side="left", padx=5)
        
        # Frame principal con dos columnas
        frame_principal = tk.Frame(self.root)
        frame_principal.pack(fill="both", expand=True, padx=5, pady=5)
        
        # COLUMNA IZQUIERDA - Historial
        frame_historial = tk.LabelFrame(frame_principal, text="📋 Transaction History", font=("Arial", 11, "bold"))
        frame_historial.pack(side="left", fill="both", expand=True, padx=5)
        
        # Tabla de movimientos
        columns = ("Nº", "Tipo", "Descripción", "Categoría", "Monto")
        self.tree = ttk.Treeview(frame_historial, columns=columns, height=15, show="headings")
        
        self.tree.column("Nº", width=30, anchor="center")
        self.tree.column("Tipo", width=80, anchor="center")
        self.tree.column("Descripción", width=150, anchor="w")
        self.tree.column("Categoría", width=100, anchor="center")
        self.tree.column("Monto", width=100, anchor="e")
        
        self.tree.heading("Nº", text="Nº")
        self.tree.heading("Tipo", text="Type")
        self.tree.heading("Descripción", text="Description")
        self.tree.heading("Categoría", text="Category")
        self.tree.heading("Monto", text="Amount")
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_historial, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        frame_acciones = tk.Frame(frame_historial, bg="#f0f0f0")
        frame_acciones.pack(fill="x", pady=(5, 10))

        tk.Button(
            frame_acciones,
            text="✏️ Edit",
            command=self.editar_movimiento,
            bg="#2196F3",
            fg="white",
            font=("Arial", 10, "bold"),
            width=12
        ).pack(side="left", padx=5)

        tk.Button(
            frame_acciones,
            text="🗑️ Delete",
            command=self.eliminar_movimiento,
            bg="#f44336",
            fg="white",
            font=("Arial", 10, "bold"),
            width=12
        ).pack(side="left", padx=5)

        self.tree.bind("<Double-1>", self._on_double_click)
        
        # COLUMNA DERECHA - Resúmenes
        frame_derecha = tk.Frame(frame_principal)
        frame_derecha.pack(side="right", fill="both", padx=5)
        
        # Resumen Financiero
        frame_resumen = tk.LabelFrame(frame_derecha, text="💰 Financial Summary", font=("Arial", 11, "bold"))
        frame_resumen.pack(fill="x", pady=5)
        
        tk.Label(frame_resumen, text="Income:", font=("Arial", 10)).pack(anchor="w", padx=10, pady=5)
        self.label_ingresos = tk.Label(frame_resumen, text="$0.00", font=("Arial", 14, "bold"), fg="#4CAF50")
        self.label_ingresos.pack(anchor="w", padx=20)
        
        tk.Label(frame_resumen, text="Expenses:", font=("Arial", 10)).pack(anchor="w", padx=10, pady=5)
        self.label_gastos = tk.Label(frame_resumen, text="$0.00", font=("Arial", 14, "bold"), fg="#f44336")
        self.label_gastos.pack(anchor="w", padx=20)
        
        tk.Label(frame_resumen, text="Balance:", font=("Arial", 10)).pack(anchor="w", padx=10, pady=5)
        self.label_balance = tk.Label(frame_resumen, text="$0.00", font=("Arial", 14, "bold"), fg="#2196F3")
        self.label_balance.pack(anchor="w", padx=20)
        
        # Gastos por Categoría
        frame_categorias = tk.LabelFrame(frame_derecha, text="🏷️ Expenses by Category", font=("Arial", 11, "bold"))
        frame_categorias.pack(fill="both", expand=True, pady=5)
        
        self.text_categorias = tk.Text(frame_categorias, height=10, width=30, font=("Courier", 9))
        self.text_categorias.pack(fill="both", expand=True, padx=10, pady=10)
        self.text_categorias.config(state="disabled")
        
        # Porcentajes por Categoría
        frame_porcentajes = tk.LabelFrame(frame_derecha, text="📊 Percentage of Expenses", font=("Arial", 11, "bold"))
        frame_porcentajes.pack(fill="both", expand=True, pady=5)
        
        self.text_porcentajes = tk.Text(frame_porcentajes, height=10, width=30, font=("Courier", 9))
        self.text_porcentajes.pack(fill="both", expand=True, padx=10, pady=10)
        self.text_porcentajes.config(state="disabled")
    
    def registrar_ingreso(self):
        """Abre el diálogo para registrar un ingreso."""
        dialogo = DialogoIngreso(self.root)
        self.root.wait_window(dialogo)
        
        if dialogo.movimiento:
            self.movimientos.append(dialogo.movimiento)
            guardar_datos(self.movimientos)
            self._actualizar_datos()
            messagebox.showinfo("Success", "Entry registered correctly")
    
    def registrar_gasto(self):
        """Abre el diálogo para registrar un gasto."""
        dialogo = DialogoGasto(self.root)
        self.root.wait_window(dialogo)
        
        if dialogo.movimiento:
            self.movimientos.append(dialogo.movimiento)
            guardar_datos(self.movimientos)
            self._actualizar_datos()
            messagebox.showinfo("Success", "Correctly recorded expense")

    def _obtener_movimiento_seleccionado(self):
        selección = self.tree.selection()
        if not selección:
            messagebox.showwarning("Atention", "Select a move from the table first.")
            return None

        item = selección[0]
        values = self.tree.item(item, "values")
        if not values:
            return None

        try:
            indice = int(values[0]) - 1
            return indice
        except (ValueError, IndexError):
            return None

    def editar_movimiento(self):
        indice = self._obtener_movimiento_seleccionado()
        if indice is None:
            return

        movimiento = self.movimientos[indice]
        if movimiento.tipo == "ingreso":
            dialogo = DialogoIngreso(self.root, movimiento=movimiento)
        else:
            dialogo = DialogoGasto(self.root, movimiento=movimiento)

        self.root.wait_window(dialogo)
        if dialogo.movimiento:
            self.movimientos[indice] = dialogo.movimiento
            guardar_datos(self.movimientos)
            self._actualizar_datos()
            messagebox.showinfo("Success", "Transaction updated movement")

    def eliminar_movimiento(self):
        indice = self._obtener_movimiento_seleccionado()
        if indice is None:
            return

        movimiento = self.movimientos[indice]
        if messagebox.askyesno("Confirm deletion", f"¿Delete {movimiento.tipo} '{movimiento.descripcion}'?"):
            self.movimientos.pop(indice)
            guardar_datos(self.movimientos)
            self._actualizar_datos()

    def _on_double_click(self, event):
        self.editar_movimiento()

    def _actualizar_datos(self):
        """Actualiza todos los datos mostrados en la interfaz."""
        # Historial
        mostrar_historial_en_tree(self.tree, self.movimientos)
        
        # Resumen
        ingresos, gastos, balance = calcular_resumen(self.movimientos)
        self.label_ingresos.config(text=f"${ingresos:.2f}")
        self.label_gastos.config(text=f"${gastos:.2f}")
        
        # Color del balance según si es positivo o negativo
        color = "#4CAF50" if balance >= 0 else "#f44336"
        self.label_balance.config(text=f"${balance:.2f}", fg=color)
        
        # Gastos por categoría
        self._actualizar_gastos_por_categoria()
        
        # Porcentajes
        self._actualizar_porcentajes()
    
    def _actualizar_gastos_por_categoria(self):
        """Actualiza la sección de gastos por categoría."""
        categorias = obtener_gastos_por_categoria(self.movimientos)
        
        self.text_categorias.config(state="normal")
        self.text_categorias.delete("1.0", "end")
        
        if not categorias:
            self.text_categorias.insert("end", "No recorded expenses")
        else:
            for categoria, monto in sorted(categorias.items(), key=lambda x: x[1], reverse=True):
                self.text_categorias.insert("end", f"{categoria}: ${monto:.2f}\n")
        
        self.text_categorias.config(state="disabled")
    
    def _actualizar_porcentajes(self):
        """Actualiza la sección de porcentajes."""
        porcentajes = obtener_porcentaje_por_categoria(self.movimientos)
        
        self.text_porcentajes.config(state="normal")
        self.text_porcentajes.delete("1.0", "end")
        
        if not porcentajes:
            self.text_porcentajes.insert("end", "No recorded expenses")
        else:
            for categoria, porcentaje in sorted(porcentajes.items(), key=lambda x: x[1], reverse=True):
                self.text_porcentajes.insert("end", f"{categoria}: {porcentaje:.1f}%\n")
        
        self.text_porcentajes.config(state="disabled")


def ejecutar_gui():
    """Inicia la aplicación con interfaz gráfica."""
    root = tk.Tk()
    app = AplicacionGUI(root)
    root.mainloop()
