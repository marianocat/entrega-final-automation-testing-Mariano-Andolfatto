import pytest
from utils.leer_datos import leer_json
from utils.logger import logger

@pytest.mark.carrito
def test_carrito(usuario_logeado):
    """
    Test para verificar la funcionalidad del carrito de compras.
    """
    from pages.cart_page import CartPage

    from pages.inventory_page import InventoryPage

    # Crear una instancia de la página de inventario
    inventory_page = InventoryPage(usuario_logeado)
    productos = leer_json("./datos/productos.json")

    for x in range(3):
        inventory_page.agregar_por_nombre(productos[x]['nombre'])

    cart_page = inventory_page.ir_al_carrito()

    assert "cart.html" in cart_page.obtener_url(), "La URL de la página de carrito no es la esperada."
    assert cart_page.obtener_titulo().upper() == "YOUR CART", "El título de la página de carrito no es el esperado."
    assert cart_page.obtener_numero_productos() == 3, "El número de productos en el carrito no es el esperado."

    cart_page.quitar_primer_producto()

    assert cart_page.obtener_numero_productos() == 2, "El número de productos en el carrito no es el esperado despues de eliminar uno."
    