"""
Módulo de modelos para representar entidades de finanzas.
"""

class Movimiento:
    """Representa un movimiento financiero (ingreso o gasto)."""
    
    def __init__(self, tipo, descripcion, monto, categoria=None):
        self.tipo = tipo  # "ingreso" o "gasto"
        self.descripcion = descripcion
        self.monto = monto
        self.categoria = categoria
    
    def to_dict(self):
        """Convierte el movimiento a un diccionario."""
        datos = {
            "tipo": self.tipo,
            "descripcion": self.descripcion,
            "monto": self.monto
        }
        if self.categoria:
            datos["categoria"] = self.categoria
        return datos
    
    @staticmethod
    def from_dict(datos):
        """Crea un movimiento desde un diccionario."""
        return Movimiento(
            tipo=datos["tipo"],
            descripcion=datos["descripcion"],
            monto=datos["monto"],
            categoria=datos.get("categoria")
        )
    
    def __repr__(self):
        if self.tipo == "ingreso":
            return f"[INGRESO] {self.descripcion} - ${self.monto:.2f}"
        else:
            return f"[GASTO] {self.descripcion} - {self.categoria} - ${self.monto:.2f}"
