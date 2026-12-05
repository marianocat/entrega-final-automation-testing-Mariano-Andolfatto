import pytest
from utils.logger import logger
import pytest_check as check

@pytest.mark.carrito
def test_carrito_Fixture(inv3Prods):
    """
    Test para verificar la funcionalidad del carrito de compras.
    """
    try:
        logger.info("Inicio del test de carrito con fixture inv3Prods.")
        
        productos_iniciales = inv3Prods.obtener_productos()
        
        if len(productos_iniciales) == 0:
            pytest.skip("No hay productos disponibles para agregar al carrito.")

        logger.info(f"Productos iniciales en el carrito agrergados por el fixture: {len(productos_iniciales)}")

        cart_page = inv3Prods.ir_al_carrito()
        logger.info("Navegación al carrito realizada.")

        check.is_true("cart.html" in cart_page.obtener_url(), "La URL de la página de carrito no es la esperada.")
        check.equal(cart_page.obtener_titulo().upper(), "YOUR CART", "El título de la página de carrito no es el esperado.")
        check.equal(cart_page.obtener_numero_productos(), 3, "El número de productos en el carrito no es el esperado.")

        logger.info("Eliminando primer producto con el metodo cart_page.quitar_primer_producto.")
        cart_page.quitar_primer_producto()
        logger.info("Producto eliminado del carrito.")

        assert cart_page.obtener_numero_productos() == 2, "El número de productos en el carrito no es el esperado despues de eliminar uno."
    except AssertionError: #esto es para no loguear las fallas de los asserts como errores inesperados de la prueba. (estos igual los agarra pytest)
        raise
    except Exception:
        logger.exception(f"Error en el test de carrito desde fixture.")
        raise
    