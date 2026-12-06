from behave import given, when, then
from pages.login_page import LoginPage
from utils.logger import logger

@given("que estoy en la pagina de login")
def usuario_en_login(context):
    logger.info("Feature Inicio de sesion, scenario Inicio de sesion exitoso, GIVEN")
    context.login_page = LoginPage(context.driver)
    context.login_page.abrir()

@when('ingreso los campos "{usuario}" y "{contraseña}"')
def step_ingresar_credenciales(context, usuario, contraseña):
    logger.info(f"Feature Inicio de sesion, scenario Inicio de sesion exitoso, WHEN con {usuario} {contraseña}")
    context.login_page.completar_usuario(usuario)
    context.login_page.completar_clave(contraseña)

@when("hace click en el boton login")
def step_click_login(context):
    logger.info("Feature Inicio de sesion, scenario Inicio de sesion exitoso, AND")
    context.login_page.hacer_clic_login()

@then("se carga la pagina de inventario")
def step_validar_pagina_actual(context):
    logger.info("Feature Inicio de sesion, scenario Inicio de sesion exitoso, THEN")
    assert "inventory.html" in context.login_page.obtener_url_actual(), "El login no redirigió a la página de inventario."
