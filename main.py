from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def ejecutar_demostracion() -> None:
    """Ejecuta una demostración básica del sistema de gestión de restaurante."""
    # 1. Instanciar el servicio principal del restaurante
    restaurante = Restaurante("La Mesa Amazónica")

    # 2. Crear objetos de tipo Producto y registrarlos en el restaurante
    plato_1 = Producto("P01", "Seco de pollo", "Plato fuerte", 6.50, disponible=True)
    plato_2 = Producto("P02", "Tilapia a la plancha", "Plato fuerte", 8.00, disponible=True)
    bebida_1 = Producto("B01", "Jugo de guayaba", "Bebida", 2.25, disponible=True)

    restaurante.registrar_producto(plato_1)
    restaurante.registrar_producto(plato_2)
    restaurante.registrar_producto(bebida_1)

    # 3. Crear objetos de tipo Cliente y registrarlos en el restaurante
    cliente_1 = Cliente("0912345678", "Carlos Valverde", mesa=4)
    cliente_2 = Cliente("0201987654", "María López", mesa=7)

    restaurante.registrar_cliente(cliente_1)
    restaurante.registrar_cliente(cliente_2)

    # 4. Asignar productos a los clientes mediante el servicio
    restaurante.asignar_producto_a_cliente("0912345678", "P01")
    restaurante.asignar_producto_a_cliente("0912345678", "B01")
    restaurante.asignar_producto_a_cliente("0201987654", "P02")

    # 5. Mostrar la información registrada de forma organizada en consola
    restaurante.mostrar_menu()
    restaurante.mostrar_clientes_y_consumos()


if __name__ == "__main__":
    ejecutar_demostracion()