import pytest
from inventory import Inventario


@pytest.fixture
def inventario_vacio():
    return Inventario()


@pytest.fixture
def inventario_con_datos():
    inv = Inventario()
    inv.agregar_producto("Teclado", precio=25.0, stock=10)
    inv.agregar_producto("Mouse", precio=15.0, stock=3)
    inv.agregar_producto("Monitor", precio=120.0, stock=0)
    return inv


def test_agregar_producto(inventario_vacio):
    p = inventario_vacio.agregar_producto("Silla", precio=80.0, stock=4)
    assert p.nombre == "Silla"
    assert p.precio == 80.0
    assert p.stock == 4


def test_agregar_producto_duplicado_lanza_error(inventario_con_datos):
    with pytest.raises(ValueError):
        inventario_con_datos.agregar_producto("Teclado", precio=30.0, stock=1)


def test_precio_negativo_lanza_error(inventario_vacio):
    with pytest.raises(ValueError):
        inventario_vacio.agregar_producto("Cable", precio=-5.0, stock=1)


def test_eliminar_producto(inventario_con_datos):
    inventario_con_datos.eliminar_producto("Mouse")
    with pytest.raises(KeyError):
        inventario_con_datos.obtener_producto("Mouse")


def test_eliminar_producto_inexistente(inventario_vacio):
    with pytest.raises(KeyError):
        inventario_vacio.eliminar_producto("NoExiste")


def test_actualizar_stock_incrementa(inventario_con_datos):
    nuevo_stock = inventario_con_datos.actualizar_stock("Mouse", 5)
    assert nuevo_stock == 8


def test_actualizar_stock_decrementa(inventario_con_datos):
    nuevo_stock = inventario_con_datos.actualizar_stock("Teclado", -4)
    assert nuevo_stock == 6


def test_actualizar_stock_no_puede_ser_negativo(inventario_con_datos):
    with pytest.raises(ValueError):
        inventario_con_datos.actualizar_stock("Mouse", -100)


def test_listar_productos(inventario_con_datos):
    productos = inventario_con_datos.listar_productos()
    assert len(productos) == 3


def test_productos_con_stock_bajo(inventario_con_datos):
    bajos = inventario_con_datos.productos_con_stock_bajo(umbral=5)
    nombres = {p.nombre for p in bajos}
    assert nombres == {"Mouse", "Monitor"}


def test_valor_total_inventario(inventario_con_datos):
    # Teclado: 25*10=250, Mouse: 15*3=45, Monitor: 120*0=0
    assert inventario_con_datos.valor_total_inventario() == 295.0
