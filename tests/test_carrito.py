import pytest
from utils.leer_datos import leer_json
from utils.logger import logger
import pytest_check as check

@pytest.mark.carrito
def test_carrito_JASON(usuario_logeado):
    """
    Test para verificar la funcionalidad del carrito de compras.
    """
    try:
        logger.info("Inicio del test de carrito con datos desde JSON.")
        from pages.inventory_page import InventoryPage

        logger.info(f"obteniendo pagina de inventario con fixture usuario_logueado")
        # Crear una instancia de la página de inventario
        inventory_page = InventoryPage(usuario_logeado)

        logger.info(f"Obteniendo productos desde JSON.")
        productos = leer_json("./datos/productos.json")

        logger.info(f"Tomando 3 productos del JSON y agregandolos por nombre al carrito.")
        for x in range(3):
            inventory_page.agregar_por_nombre(productos[x]['nombre'])

        logger.info(f"Navegando al carrito.")
        cart_page = inventory_page.ir_al_carrito()

        logger.info(f"Verificando la URL de la página de carrito.")
        check.is_true("cart.html" in cart_page.obtener_url(), "La URL de la página de carrito no es la esperada.")

        logger.info(f"Verificando el título de la página de carrito.")
        check.equal(cart_page.obtener_titulo().upper(), "YOUR CART", "El título de la página de carrito no es el esperado.")

        logger.info(f"Verificando el número de productos en el carrito.")
        check.equal(cart_page.obtener_numero_productos(), 3, "El número de productos en el carrito no es el esperado.")

        logger.info(f"Eliminando primer producto con el metodo cart_page.quitar_primer_producto.")
        cart_page.quitar_primer_producto()

        logger.info(f"Verificando el número de productos en el carrito despues de eliminar uno.")
        check.equal(cart_page.obtener_numero_productos(), 2, "El número de productos en el carrito no es el esperado despues de eliminar uno.")

    except AssertionError: #esto es para no loguear las fallas de los asserts como errores inesperados de la prueba. (estos igual los agarra pytest)
        raise
    except Exception:
        logger.exception(f"Error en el test de carrito desde JSON.")
        raise