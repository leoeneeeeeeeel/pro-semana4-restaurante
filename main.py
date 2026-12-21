from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main() -> None:
    # Crear el servicio principal del restaurante
    restaurante = Restaurante("La Sazón Quiteña")

    # Crear productos
    plato1 = Producto("Encebollado", 4.50, "Plato fuerte")
    bebida1 = Producto("Jugo de tomate", 2.00, "Bebida")

    # Crear clientes
    cliente1 = Cliente("Camila", 3)
    cliente2 = Cliente("Mateo", 5)

    # Registrar en el restaurante
    restaurante.agregar_producto(plato1)
    restaurante.agregar_producto(bebida1)
    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)

    # Registrar pedidos
    restaurante.asignar_pedido(cliente1, plato1)
    restaurante.asignar_pedido(cliente2, bebida1)

    # Mostrar salida organizada
    restaurante.mostrar_resumen()


if __name__ == "__main__":
    main()
