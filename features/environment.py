
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from utils.logger import logger

import pathlib
from datetime import datetime

from behave.model import ScenarioOutline
from utils.leer_datos import leer_csv

SCREEN_DIR = pathlib.Path('reports/screens')
SCREEN_DIR.mkdir(parents=True, exist_ok=True)

def before_all(context):
    logger.info("BEHAVE before_all")
    options = Options()
    options.add_argument("--headless") #no displayar interfaz grafica
    context.driver=webdriver.Firefox(options=options)

def before_feature(context, feature):
    for scenario in feature.scenarios:
        if (
            isinstance(scenario, ScenarioOutline)
            and "login_csv" in scenario.tags
        ):
            ruta = (
                pathlib.Path(__file__).resolve().parent.parent
                / "datos"
                / "login.csv"
            )
            datos = leer_csv(ruta)

            if not datos:
                raise ValueError(f"El CSV no contiene casos: {ruta}")

            tabla = scenario.examples[0].table
            tabla.rows.clear()

            for usuario, clave, resultado in datos:
                tabla.add_row([usuario, clave, resultado])

def after_scenario(context, scenario):
    logger.info(f"BEHAVE cerrando scenario {scenario}")
    if ("inventory.html" in context.driver.current_url):
        from pages.inventory_page import InventoryPage
        ip = InventoryPage(context.driver)
        ip.reset_status()
        ip.hacer_logout()

def after_step(context, step):
    logger.info(f"BEHAVE after step {step}")
    if step.status == 'failed' and hasattr(context, 'driver'):
        timestamp = datetime.now().strftime('%H%M%S')
        file = SCREEN_DIR / f"{step.name}_{timestamp}.png"
        context.driver.save_screenshot(str(file))

def after_all(context):
    logger.info("BEHAVE after_all")
    context.driver.quit()
