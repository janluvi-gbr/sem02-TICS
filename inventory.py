"""
Sistema simple de Gestión de Inventario.

Permite agregar productos, actualizar stock, eliminar productos,
consultar productos con stock bajo y calcular el valor total del inventario.
"""


class Producto:
    def __init__(self, nombre: str, precio: float, stock: int):
        if precio < 0:
            raise ValueError("El precio no puede ser negativo")
        if stock < 0:
            raise ValueError("El stock no puede ser negativo")
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def __repr__(self):
        return f"Producto(nombre={self.nombre!r}, precio={self.precio}, stock={self.stock})"


class Inventario:
    def __init__(self):
        self._productos = {}

    def agregar_producto(self, nombre: str, precio: float, stock: int = 0):
        """Agrega un producto nuevo. Lanza error si ya existe."""
        if nombre in self._productos:
            raise ValueError(f"El producto '{nombre}' ya existe")
        self._productos[nombre] = Producto(nombre, precio, stock)
        return self._productos[nombre]

    def eliminar_producto(self, nombre: str):
        """Elimina un producto del inventario."""
        if nombre not in self._productos:
            raise KeyError(f"El producto '{nombre}' no existe")
        del self._productos[nombre]

    def actualizar_stock(self, nombre: str, cantidad: int):
        """Suma (o resta, si cantidad es negativa) unidades al stock."""
        if nombre not in self._productos:
            raise KeyError(f"El producto '{nombre}' no existe")
        nuevo_stock = self._productos[nombre].stock + cantidad
        if nuevo_stock < 0:
            raise ValueError("El stock resultante no puede ser negativo")
        self._productos[nombre].stock = nuevo_stock
        return nuevo_stock

    def obtener_producto(self, nombre: str) -> Producto:
        if nombre not in self._productos:
            raise KeyError(f"El producto '{nombre}' no existe")
        return self._productos[nombre]

    def listar_productos(self):
        """Devuelve la lista de todos los productos."""
        return list(self._productos.values())

    def productos_con_stock_bajo(self, umbral: int = 5):
        """Devuelve los productos cuyo stock es menor o igual al umbral."""
        return [p for p in self._productos.values() if p.stock <= umbral]

    def valor_total_inventario(self) -> float:
        """Calcula el valor total del inventario (precio * stock, sumado)."""
        return sum(p.precio * p.stock for p in self._productos.values())
