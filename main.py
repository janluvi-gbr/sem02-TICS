"""
Punto de entrada de la aplicación.
Se ejecuta como parte del 'build' para verificar que el módulo
principal importa y funciona correctamente end-to-end.
"""
from inventory import Inventario


def main():
    inv = Inventario()
    inv.agregar_producto("Teclado", precio=25.0, stock=10)
    inv.agregar_producto("Mouse", precio=15.0, stock=3)

    print("Productos en inventario:")
    for p in inv.listar_productos():
        print(f"  - {p.nombre}: {p.stock} unidades a ${p.precio}")

    print(f"Valor total del inventario: ${inv.valor_total_inventario()}")
    print("Aplicación ejecutada correctamente ✅")


if __name__ == "__main__":
    main()
