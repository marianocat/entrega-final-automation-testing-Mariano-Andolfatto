from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest
import utils.utiles as utiles
from utils.logger import logger
import pytest_check as check

_URI_LOGIN = "https://www.saucedemo.com/"

@pytest.mark.login
def test_login_exitoso(driver):
    try:
        logger.info(f"Intentando login exitoso con funcion helper.")
        utiles.try_login(driver, "standard_user", "secret_sauce")

        titulo = driver.title

        # Validar el URL despues del login
        check.is_true("inventory.html" in driver.current_url, f"URL incorrecta: {driver.current_url}")
        check.equal(titulo, "Swag Labs", f"Título incorrecto: {titulo}")
    except AssertionError:
        raise
    except Exception:
        logger.exception("Error en test de login exitoso.")
        raise

@pytest.mark.login
def test_login_fallido(driver):
    try:
        logger.info(f"Intentando login fallido con funcion helper.")
        utiles.try_login(driver, "standard_user", "wrong_password")

        msj_error = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
        )
        
        msj_error_text = msj_error.text

        # Validar que el mensaje de error sea el esperado
        check.equal(msj_error_text, "Epic sadface: Username and password do not match any user in this service", f"Mensaje incorrecto: {msj_error_text}")
        check.equal(driver.current_url, utiles.URI_LOGIN, f"URL incorrecta: {driver.current_url}")
    except AssertionError:
        raise
    except Exception:
        logger.exception("Error en test de login fallido.")
        raise

@pytest.mark.pagproductos
def test_ctrlProductos(driver):
    """
    Verificamos la presencia de elementos clave (productos, menu)
    """
    try:
        logger.info(f"Intentando login exitoso con funcion helper.")
        utiles.try_login(driver, "standard_user", "secret_sauce")
        
        # Validar que el título de la página sea el esperado
        check.equal(driver.title, "Swag Labs", f"Título incorrecto: {driver.title}")

        productos = WebDriverWait(driver, 10).until(
            EC.visibility_of_all_elements_located((By.CLASS_NAME, "inventory_item"))
        )

        check.is_true(len(productos) > 0, "No se encontraron productos en la página de inventario.")

        btnMenu = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.ID, "react-burger-menu-btn"))
        )
        btnCarrito = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[data-test='shopping-cart-link']"))
        )
        cmbOrdenar = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "product_sort_container"))
        )
        contacto = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "social"))
        )

        check.is_true(btnMenu.is_displayed(), "El botón de menú no está presente en la página de inventario.")
        check.is_true(btnCarrito.is_displayed(), "El botón del carrito no está presente en la página de inventario.")
        check.is_true(cmbOrdenar.is_displayed(), "El combo de ordenar no está presente en la página de inventario.")
        check.is_true(contacto.is_displayed(), "El contacto no está presente en la página de inventario.")
    except AssertionError:
        raise
    except Exception:
        logger.exception("Error en test test_ctrlProductos.")
        raise

@pytest.mark.carrito
def test_carrito(driver):
    """
    Verificamos que el carrito de compras funcione correctamente.
    """
    try:
        utiles.try_login(driver, "standard_user", "secret_sauce")
        utiles.reset_status(driver)

        # Agregar un producto al carrito
        btnAgregar = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))
        )
        btnAgregar.click()

        carritoCantProd = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='shopping-cart-badge']"))
        ).text

        check.equal(carritoCantProd, "1", f"La cantidad de productos en el carrito es incorrecta: {carritoCantProd}")

        btnCarrito = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-test='shopping-cart-link']"))
        )
        btnCarrito.click()

        labelsProductos = WebDriverWait(driver, 10).until(
            EC.visibility_of_all_elements_located((By.CLASS_NAME, "inventory_item_name"))
        )

        check.is_true("Sauce Labs Backpack" in [label.text for label in labelsProductos], "El producto agregado no se encuentra en el carrito.")
    except AssertionError:
        raise
    except Exception:
        logger.exception("Error en test test_carrito sin POM.")
        raise