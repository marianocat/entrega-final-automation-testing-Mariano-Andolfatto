@login
Feature: Inicio de sesion

    Scenario: Inicio de sesion exitoso
        Given que estoy en la pagina de login
        When ingreso los campos "standard_user" y "secret_sauce"
        And hace click en el boton login
        Then se carga la pagina de inventario