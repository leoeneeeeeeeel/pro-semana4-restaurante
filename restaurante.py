from modelos.cliente import Cliente
from modelos.producto import Producto


class Restaurante:
    """Administra el menú de productos, clientes y pedidos básicos."""

    def __init__(self, nombre: str):
        self.nombre = nombre
        self.menu: list[Producto] = []
        self.clientes: list[Cliente] = []
        self.pedidos: list[tuple[Cliente, Producto]] = []

    def agregar_producto(self, producto: Producto) -> None:
        self.menu.append(producto)

    def registrar_cliente(self, cliente: Cliente) -> None:
        self.clientes.append(cliente)

    def asignar_pedido(self, cliente: Cliente, producto: Producto) -> None:
        self.pedidos.append((cliente, producto))

    def mostrar_resumen(self) -> None:
        print(f"=== {self.nombre} ===")
        print("\nMenú:")
        for prod in self.menu:
            print(f"  - {prod}")

        print("\nClientes:")
        for cli in self.clientes:
            print(f"  - {cli}")

        print("\nPedidos activos:")
        for cli, prod in self.pedidos:
            print(f"  - {cli.nombre} (Mesa {cli.mesa}) pidió: {prod.nombre} (${prod.precio:.2f})")
