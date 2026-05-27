"""
Módulo con diálogos para entrada de datos en la GUI.
"""

import tkinter as tk
from tkinter import simpledialog, messagebox, ttk
from models import Movimiento
from operations import CATEGORIAS_PREDEFINIDAS


class DialogoIngreso(tk.Toplevel):
    """Diálogo para registrar o editar un ingreso."""
    
    def __init__(self, parent, movimiento=None):
        super().__init__(parent)
        self.movimiento = None
        self.title("Edit Income" if movimiento else "Register Income")
        self.geometry("350x150")
        self.resizable(False, False)
        
        # Centro la ventana
        self.transient(parent)
        self.grab_set()
        
        # Labels y entries
        tk.Label(self, text="Description:", font=("Arial", 10)).grid(row=0, column=0, sticky="w", padx=10, pady=10)
        self.entrada_desc = tk.Entry(self, width=30)
        self.entrada_desc.grid(row=0, column=1, padx=10, pady=10)
        
        tk.Label(self, text="Amount:", font=("Arial", 10)).grid(row=1, column=0, sticky="w", padx=10, pady=10)
        self.entrada_monto = tk.Entry(self, width=30)
        self.entrada_monto.grid(row=1, column=1, padx=10, pady=10)

        if movimiento:
            self.entrada_desc.insert(0, movimiento.descripcion)
            self.entrada_monto.insert(0, str(movimiento.monto))
        
        # Botones
        frame_botones = tk.Frame(self)
        frame_botones.grid(row=2, column=0, columnspan=2, pady=20)
        
        tk.Button(frame_botones, text="Save", command=self.guardar, bg="#4CAF50", fg="white", width=10).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Cancel", command=self.cancel, bg="#f44336", fg="white", width=10).pack(side="left", padx=5)
    
    def guardar(self):
        try:
            descripcion = self.entrada_desc.get().strip()
            monto = float(self.entrada_monto.get())
            
            if not descripcion:
                messagebox.showerror("Error", "Please, enter a description")
                return
            if monto <= 0:
                messagebox.showerror("Error", "The amount must be greater than 0")
                return
            
            self.movimiento = Movimiento("ingreso", descripcion, monto)
            self.destroy()
        except ValueError:
            messagebox.showerror("Error", "The amount must be a valid number.")
    
    def cancel(self):
        self.destroy()


class DialogoGasto(tk.Toplevel):
    """Diálogo para registrar o editar un gasto."""
    
    def __init__(self, parent, movimiento=None):
        super().__init__(parent)
        self.movimiento = None
        self.title("Edit Expense" if movimiento else "Register Expense")
        self.geometry("350x200")
        self.resizable(False, False)
        
        # Centro la ventana
        self.transient(parent)
        self.grab_set()
        
        # Labels y entries
        tk.Label(self, text="Description:", font=("Arial", 10)).grid(row=0, column=0, sticky="w", padx=10, pady=10)
        self.entrada_desc = tk.Entry(self, width=30)
        self.entrada_desc.grid(row=0, column=1, padx=10, pady=10)
        
        tk.Label(self, text="Category:", font=("Arial", 10)).grid(row=1, column=0, sticky="w", padx=10, pady=10)
        self.categoria_var = tk.StringVar()
        self.entrada_cat = ttk.Combobox(self, textvariable=self.categoria_var, values=CATEGORIAS_PREDEFINIDAS, state="readonly", width=28)
        self.entrada_cat.grid(row=1, column=1, padx=10, pady=10)
        self.entrada_cat.set(CATEGORIAS_PREDEFINIDAS[0])

        tk.Label(self, text="Amount:", font=("Arial", 10)).grid(row=2, column=0, sticky="w", padx=10, pady=10)
        self.entrada_monto = tk.Entry(self, width=30)
        self.entrada_monto.grid(row=2, column=1, padx=10, pady=10)

        if movimiento:
            self.entrada_desc.insert(0, movimiento.descripcion)
            if movimiento.categoria:
                self.entrada_cat.set(movimiento.categoria)
            self.entrada_monto.insert(0, str(movimiento.monto))
        
        # Botones
        frame_botones = tk.Frame(self)
        frame_botones.grid(row=3, column=0, columnspan=2, pady=20)
        
        tk.Button(frame_botones, text="Save", command=self.guardar, bg="#4CAF50", fg="white", width=10).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Cancel", command=self.cancel, bg="#f44336", fg="white", width=10).pack(side="left", padx=5)
    
    def guardar(self):
        try:
            descripcion = self.entrada_desc.get().strip()
            categoria = self.entrada_cat.get().strip()
            monto = float(self.entrada_monto.get())
            
            if not descripcion:
                messagebox.showerror("Error", "Please, enter a description")
                return
            if not categoria:
                messagebox.showerror("Error", "Please, enter a category")
                return
            if monto <= 0:
                messagebox.showerror("Error", "The amount must be greater than 0")
                return
            
            self.movimiento = Movimiento("gasto", descripcion, monto, categoria)
            self.destroy()
        except ValueError:
            messagebox.showerror("Error", "The amount must be a valid number")
    
    def cancel(self):
        self.destroy()
