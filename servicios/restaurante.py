from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """Gestiona los productos, clientes y pedidos registrados en el restaurante."""

    def __init__(self, nombre_restaurante: str):
        self.nombre = nombre_restaurante
        self.productos = []  # Lista de objetos Producto
        self.clientes = []   # Lista de objetos Cliente

    def registrar_producto(self, producto: Producto) -> None:
        """Agrega un nuevo producto al menú del restaurante."""
        self.productos.append(producto)

    def registrar_cliente(self, cliente: Cliente) -> None:
        """Registra un cliente en el sistema."""
        self.clientes.append(cliente)

    def asignar_producto_a_cliente(self, identificacion_cliente: str, codigo_producto: str) -> bool:
        """Busca un cliente y un producto para registrar el pedido."""
        cliente_encontrado = self._buscar_cliente(identificacion_cliente)
        producto_encontrado = self._buscar_producto(codigo_producto)

        if cliente_encontrado and producto_encontrado and producto_encontrado.disponible:
            cliente_encontrado.agregar_pedido(producto_encontrado)
            return True
        return False

    def mostrar_menu(self) -> None:
        """Imprime en consola los productos registrados."""
        print(f"\n=== MENÚ DE {self.nombre.upper()} ===")
        if not self.productos:
            print("No hay productos registrados.")
            return
        for producto in self.productos:
            print(producto)  # Utiliza automáticamente Producto.__str__()

    def mostrar_clientes_y_consumos(self) -> None:
        """Imprime en consola los clientes registrados y el detalle de sus pedidos."""
        print(f"\n=== CLIENTES Y PEDIDOS - {self.nombre.upper()} ===")
        if not self.clientes:
            print("No hay clientes registrados.")
            return
        for cliente in self.clientes:
            print(cliente)  # Utiliza automáticamente Cliente.__str__()
            if cliente.pedidos:
                for item in cliente.pedidos:
                    print(f"   - {item.nombre} (${item.precio:.2f})")
            else:
                print("   - Sin productos asignados.")

    def _buscar_producto(self, codigo: str):
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        return None

    def _buscar_cliente(self, identificacion: str):
        for cliente in self.clientes:
            if cliente.identificacion == identificacion:
                return cliente
        return None