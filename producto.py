class Producto:
    """Representa un plato o bebida disponible en el restaurante."""

    def __init__(self, nombre: str, precio: float, categoria: str):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    def __str__(self) -> str:
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f}"
