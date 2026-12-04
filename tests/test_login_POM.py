import pytest
from pages.login_page import LoginPage
from utils.logger import logger

@pytest.mark.login
def test_login_valido(driver):
    """
    Test para verificar el login con credenciales válidas.
    """
    try:
        logger.info("Iniciando test de login válido")

        login_page = LoginPage(driver)
        
        logger.info("Verificando título de la solapa")
        assert login_page.obtener_titulo_solapa() == "Swag Labs"

        # Realizar login con credenciales válidas
        logger.info("Realizando login con credenciales válidas harcodeadas")
        login_page.login_completo("standard_user", "secret_sauce")

        logger.info("Verificando redirección a la página de inventario")
        assert "inventory.html" in login_page.obtener_url_actual(), "El login no redirigió a la página de inventario."

    except AssertionError:
        raise
    except Exception:
        logger.exception("Error inesperado en el test de login válido (sin uso de archivo de datos).")
        raise

@pytest.mark.login
def test_login_fallido(driver):
    """
    Test para verificar el login con credenciales inválidas.
    """
    try:
        logger.info("Iniciando test de login fallido")
        login_page = LoginPage(driver)

        logger.info("Invocando login_completo con credenciales inválidas")
        # Realizar login con credenciales inválidas
        login_page.login_completo("standard_user", "wrong_password")

        # Validar que el mensaje de error sea el esperado
        logger.info("Validando mensaje de error")
        assert login_page.esta_error_visible(), "El mensaje de error no es visible."
        assert login_page.obtener_mensaje_error() == "Epic sadface: Username and password do not match any user in this service", f"Mensaje incorrecto: {login_page.obtener_mensaje_error()}"
        assert login_page.obtener_url_actual() == login_page._URL_LOGIN, f"El URL cambio cuando no se esperaba. {login_page.driver.current_url}"
    
    except AssertionError: 
                raise
    except Exception:
        logger.exception(f"Error en test de login fallido.")
        raise