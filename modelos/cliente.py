class Cliente:
    """Representa a un cliente que realiza o consume pedidos."""

    def __init__(self, nombre: str, mesa: int):
        self.nombre = nombre
        self.mesa = mesa

    def __str__(self) -> str:
        return f"Cliente: {self.nombre} | Mesa: {self.mesa}"
