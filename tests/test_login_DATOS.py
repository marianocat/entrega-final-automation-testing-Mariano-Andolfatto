import pytest
from pages.login_page import LoginPage
from utils.leer_datos import leer_csv
from utils.logger import logger

logger.info("Inicio del test de login con datos parametrizados desde CSV.")
DATOS_LOGIN = leer_csv("datos/login.csv")
logger.info(f"Datos de login cargados desde CSV. {len(DATOS_LOGIN)} casos cargados.")

@pytest.mark.login
@pytest.mark.parametrize("usuario, clave, resultado", DATOS_LOGIN)
def test_login(driver, usuario, clave, resultado):
    """
    Test para verificar el login con credenciales válidas.
    """
    try:
        logger.info(f"Inicio del test de login con usuario: {usuario}, clave: {clave}, resultado esperado: {resultado}")

        login_page = LoginPage(driver)
        login_page.login_completo(usuario, clave)

        logger.info(f"Credenciales ingrersadas.")

        if resultado.lower() == "ok":
            assert "inventory.html" in login_page.obtener_url_actual(), "El login no redirigió a la página de inventario."
            logger.info(f"Login exitoso para el usuario: {usuario}")
        else:
            assert login_page.esta_error_visible(), "El mensaje de error no es visible."
            logger.info("Visibilidad del mensaje validada.")
            assert login_page.obtener_mensaje_error() == resultado, f"Mensaje incorrecto: {login_page.obtener_mensaje_error()}. usr: {usuario}, pass: {clave}"
            logger.info("Contenido del mensaje validado.")
            assert login_page.obtener_url_actual() == login_page._URL_LOGIN, f"El URL cambio cuando no se esperaba. {login_page.driver.current_url}"
            logger.info("URL de la página validada.")
    except AssertionError: #esto es para no loguear las fallas de los asserts como errores inesperados de la prueba. (estos igual los agarra pytest)
        raise
    except Exception:
        logger.exception(f"Error en el test de login desde datos csv.")
        raise

