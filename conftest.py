from datetime import datetime
import re
from uuid import uuid4
import pytest
# from pytest_html import report
import pytest_html
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
import requests


@pytest.fixture(scope="function")
def driver():
    """
    Fixture para obtener una instancia del navegador Firefox y cerrarlo después de la prueba.
    """
    options = Options()
    options.add_argument("--headless") #no displayar interfaz grafica
    driver = webdriver.Firefox(options=options)
    try:
        driver.set_window_size(1366, 768)
        yield driver
    finally:
        if driver is not None:
            driver.quit()

@pytest.fixture(scope="function")
def usuario_logeado(driver):
    """
    Fixture para obtener un usuario logeado en la aplicación.
    Usa el boton de reset status de la app para asegurarse de que el usuario esté en un estado limpio antes de cada prueba.
    """
    from pages.login_page import LoginPage
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support import expected_conditions as EC

    login_page = LoginPage(driver).login_completo("standard_user", "secret_sauce")
    login_page.driver.find_element(By.ID, "react-burger-menu-btn").click()
    login_page.wait.until(EC.element_to_be_clickable((By.ID, "reset_sidebar_link"))).click()
    login_page.driver.refresh()
    return login_page.driver

@pytest.fixture(scope="function")
def inv3Prods(usuario_logeado):
    """
    Fixture para obtener la página de inventario después de iniciar sesión.
    """
    from pages.inventory_page import InventoryPage
    inventario = InventoryPage(usuario_logeado)
    
    inventario.agregar_primer_producto()
    inventario.agregar_primer_producto()
    inventario.agregar_primer_producto()

    return InventoryPage(usuario_logeado)

@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    """Para evitar que se genere el reporte cuando se ejecuta pytest --collect-only
    Eso ocurre al hacer cambios en el IDE como modificar o eliminar archivos
    """
    if config.option.collectonly:
        config.option.htmlpath = None
        return
    
    fecha_hora = datetime.now().strftime("%Y%m%d_%H_%M_%S")
    nombre = f"reports/{fecha_hora}_reporte.html"
    config.option.htmlpath = str(config.rootpath / nombre)

@pytest.hookimpl
def pytest_html_report_title(report):
    report.title = "TalentoLab – Resumen de ejecución"

@pytest.hookimpl
def pytest_html_results_summary(prefix, summary, postfix):
    prefix.append("<p>Suite UI + API completa</p>") 

@pytest.hookimpl
def pytest_html_results_table_header(cells):
    """Añade una columna 'URL' justo después de 'Test ID'."""
    cells.insert(2, "<th>URL</th>")

@pytest.hookimpl
def pytest_html_results_table_row(report, cells):
    """Rellena la columna con la URL almacenada en el atributo
    'page_url' venga de api o de driver."""
    cells.insert(2, f"<td>{getattr(report, 'page_url', '-')}</td>")

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    report.description = str(item.function.__doc__)

    if report.when == "call" and report.outcome == "failed": #detecto el fallo
        # Captura de pantalla para los tests de UI.
        driver = item.funcargs.get("driver")
        if driver is not None:
            #item.config.rootpath es un objeto pathlib.Path y funciona aunque ejecute desde otra carpeta
            carpeta = item.config.rootpath / "reports" / "screenshots"
            carpeta.mkdir(parents=True, exist_ok=True)
            nombre_test = re.sub(r"[^A-Za-z0-9_-]", "_", item.originalname or item.name)[:60] #El item.name tenia caracteres no validos para nombre de archivo.
            #Como voy a embeber laimagen, mejor dejo que se pisen porque cada version queda dentro del html como base64
            #archivo = carpeta / f"{nombre_test}_{uuid4().hex}.png" #Le pongo un identificador unico.
            archivo = carpeta / f"{nombre_test}.png"

            driver.save_screenshot(str(archivo))
            extras = getattr(report, "extras", [])
            #Si uso el metodo driver.get_screenshot_as_base64() no tengo que guardar el archivo. no necesito convertir a base64 a mano.
            extras.append(pytest_html.extras.png(driver.get_screenshot_as_base64()))
            report.extras = extras

    # URL guardada por un test de API.
    report.page_url = getattr(item, "page_url", "-")

    # URL del navegador para los tests de UI.
    if report.when in ("setup", "call"):
        driver = item.funcargs.get("driver")
        if driver is not None:
            report.page_url = driver.current_url

############################

@pytest.fixture
def base_url():
    return "https://reqres.in/api"

@pytest.fixture
def headers():
    return { "x-api-key": "reqres_39a886a194cc400fa29d8e4064b14ff8"}

##############################

BASE = 'https://jsonplaceholder.typicode.com' 

@pytest.fixture(scope='module') 
def posts_url(): 
    return f"{BASE}/posts" 

@pytest.fixture(scope='module') 
def post_by_id_url(): 
    def _get_url(post_id): #Defino una funcion que recibe un parametro y devuelve la url completa
        return f"{BASE}/posts/{post_id}" 
    return _get_url #Estoy devolviendo la funcion para que pueda ser llamada con un parametro

@pytest.fixture(scope='module')
def created_post(posts_url):
    payload= {
        "title": "Post para testing",
        "body": "Contenido de prueba",
        "userId": 1
    }

    response = requests.post(posts_url, json=payload)

    assert response.status_code == 201, f"Error en created_post: {response.status_code} - {response.text}"
    
    yield response
#Me aseguro de que no quede el post creado en el servidor despues de la prueba. Esto es importante para no ensuciar el entorno de pruebas.
    request = requests.delete(f"{posts_url}/{response.json()['id']}")

