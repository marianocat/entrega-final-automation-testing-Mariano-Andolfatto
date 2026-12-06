
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from utils.logger import logger

import pathlib
from datetime import datetime

SCREEN_DIR = pathlib.Path('reports/screens')
SCREEN_DIR.mkdir(parents=True, exist_ok=True)

def before_all(context):
    logger.info("BEHAVE before_all")
    options = Options()
    options.add_argument("--headless") #no displayar interfaz grafica
    context.driver=webdriver.Firefox(options=options)

def after_scenario(context, scenario):
    logger.info(f"BEHAVE iniciando scenario {scenario}")
    if ("inventory.html" in context.driver.current_url):
        from pages.inventory_page import InventoryPage
        ip = InventoryPage(context.driver)
        ip.hacer_logout()

def after_step(context, step):
    if step.status == 'failed' and hasattr(context, 'driver'):
        timestamp = datetime.utcnow().strftime('%H%M%S')
        file = SCREEN_DIR / f"{step.name}_{timestamp}.png"
        context.driver.save_screenshot(str(file))

def after_all(context):
    logger.info("BEHAVE after_all")
    context.driver.quit()
