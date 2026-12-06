@login
Feature: Inicio de sesion
    Background:
        Given que estoy en la pagina de login

    Scenario: Inicio de sesion exitoso
        When ingreso los campos "standard_user" y "secret_sauce"
        And hace click en el boton login
        Then se carga la pagina de inventario

    Scenario: Inicio de sesion fallido
        When ingreso los campos "standard_user" y "wrong_pass"
        And hace click en el boton login
        Then se muestra el mensaje de error "Epic sadface: Username and password do not match any user in this service"
        And se permanece en la pagnia de login

    @login_csv
    Scenario Outline: Inicio de sesion con <usuario>
        When ingreso los campos "<usuario>" y "<clave>"
        And hace click en el boton login
        Then el resultado del login es "<resultado>"

        Examples:
            | usuario | clave | resultado |