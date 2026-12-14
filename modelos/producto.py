class Producto:
    """Representa un plato, bebida o producto disponible en el restaurante."""

    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float, disponible: bool = True):
        # Inicializa los atributos principales del producto
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    def cambiar_disponibilidad(self, estado: bool) -> None:
        """Actualiza si el producto está disponible o agotado."""
        self.disponible = estado

    def actualizar_precio(self, nuevo_precio: float) -> None:
        """Actualiza el precio del producto si el valor es válido."""
        if nuevo_precio > 0:
            self.precio = nuevo_precio

    def __str__(self) -> str:
        estado_texto = "Disponible" if self.disponible else "Agotado"
        return f"[{self.codigo}] {self.nombre} ({self.categoria}) - ${self.precio:.2f} [{estado_texto}]"