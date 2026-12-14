class Cliente:
    """Representa a un cliente del restaurante y los productos que ha solicitado."""

    def __init__(self, identificacion: str, nombre: str, mesa: int):
        # Atributos principales del cliente
        self.identificacion = identificacion
        self.nombre = nombre
        self.mesa = mesa
        self.pedidos = []  # Lista de objetos Producto asociados al cliente

    def agregar_pedido(self, producto) -> None:
        """Registra un producto solicitado por el cliente."""
        self.pedidos.append(producto)

    def calcular_total(self) -> float:
        """Calcula el monto total acumulado de los productos del cliente."""
        return sum(item.precio for item in self.pedidos)

    def __str__(self) -> str:
        total = self.calcular_total()
        return f"Cliente: {self.nombre} (ID: {self.identificacion}) | Mesa: {self.mesa} | Total: ${total:.2f}"