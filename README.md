# Curso Automation testing - Entrerga Final
## Propósito del proyecto
Aplicar automatización sobre flujos de navegación y servicios HTTP, utilizando Page Object Model (POM), fixtures, datos externos, reportes y registros de ejecución.

## Alcance

| Área | Cobertura implementada |
| --- | --- |
| Login en SauceDemo | Credenciales válidas e inválidas, mensajes de error y casos parametrizados desde CSV. |
| Catálogo | Título, disponibilidad de productos y agregado al carrito. |
| Carrito | Agregado de productos, validación de cantidades y eliminación de un producto. |
| API ReqRes | Consulta, creación y eliminación de usuarios. |
| API JSONPlaceholder | Consulta de posts y flujo de creación, actualización y eliminación. |
| BDD | Escenarios de login escritos en Gherkin, incluyendo ejemplos cargados desde CSV. |

Los tests de API validan, según el caso, códigos de estado, encabezados, estructura JSON, contenido y tiempos de respuesta.

## Tecnologías utilizadas

- **Python**: lenguaje de programación.
- **Selenium WebDriver y Firefox**: automatización del navegador.
- **pytest**: ejecución de pruebas, fixtures, parametrización y marcadores.
- **pytest-html**: reportes HTML con evidencias.
- **pytest-check**: múltiples verificaciones sin detenerse en la primera falla de tipo check.
- **pytest-rerunfailures**: reintentos de pruebas configuradas para ello.
- **Requests**: llamadas HTTP para pruebas de API.
- **Behave y Gherkin**: escenarios BDD.
- **logging**: registros de ejecución.
- **Git, GitHub y GitHub Actions**: control de versiones y ejecución automatizada.

Las versiones fijadas de las dependencias se encuentran en `requirements.txt`. El archivo `requirements.in` enumera las dependencias principales.

## Estructura del proyecto:
```text
EntregaFinal/
├── .github/
│   └── workflows/
│       └── tests.yml             # Ejecución de pytest en GitHub Actions
├── datos/
│   ├── login.csv                 # Casos de login
│   └── productos.json            # Datos de productos
├── features/
│   ├── environment.py            # Hooks y ciclo de vida de Behave
│   ├── login.feature             # Escenarios Gherkin
│   └── steps/
│       └── login_steps.py         # Implementación de los pasos
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   └── cart_page.py
├── test_api/
│   ├── test_users_api.py          # ReqRes
│   └── test_post_lifecycle.py     # JSONPlaceholder
├── tests/
│   ├── saucedemo_test.py          # Pruebas de la implementación inicial
│   ├── test_login_POM.py
│   ├── test_login_DATOS.py
│   ├── test_catalog.py
│   ├── test_carrito.py
│   └── test_cart_con_fixture.py
├── utils/
│   ├── leer_datos.py              # Lectura de CSV y JSON
│   ├── logger.py                  # Configuración de logs
│   └── utiles.py
├── reports/                      # Reportes y capturas generados
├── logs/                         # Logs generados
├── conftest.py                   # Fixtures y personalización del reporte
├── pytest.ini                    # Descubrimiento, marcadores y opciones
├── requirements.in
└── requirements.txt
```

## Requisitos previos

- Python y pip disponibles en el equipo. La versión declarada en el workflow de GitHub Actions es `3.14.7`; conviene verificar su disponibilidad antes de replicar esa configuración.
- Firefox instalado para ejecutar las pruebas UI y BDD.
- Acceso a Internet para instalar dependencias y acceder a los servicios bajo prueba.
- Acceso a una clave válida de ReqRes para las pruebas que la requieren.

El código utiliza `webdriver.Firefox()` sin indicar una ruta de driver. La resolución del driver depende de Selenium y del entorno; su descarga automática puede requerir acceso a Internet.

## SetUp e Instalacion de dependencias
Antes de empezar es altamente recomendable aislar el proyecto de otros usando un entorno especifico.

```ps
python -m venv .\env
```
Luego instalar las dependencias y activar el entorno:
```ps
.\env\Scripts\python.exe -m pip install -r .\requirements.txt
.\env\Scripts\Activate.ps1
```
Si la activacion del entorno falla por la politica de control de ejecucion de scripts, ejecutar el siguiente comando para permitir la ejecucion de scripts FIRMADOS en su origen:
```ps
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

## Ejecucion de las pruebas

El archivo pytest.ini ya esta preparado para ubicar correctamente los archivos y funciones de test para su ejecucion.<br> Ademas configura la generacion de reporte en HTML por lo que solo será necesaria la invocacion de pytest.
```ps
pytest
```

Si se quieren correr partes especificas de las pruebas, se puede optar por alguno de los siguientes comandos:

```ps
pytest tests/                  # Pruebas UI
pytest test_api/               # Pruebas API
pytest -m productos            # Catálogo
pytest -m "api and smoke"      # Pruebas API marcadas como smoke
behave                         # Escenarios BDD
behave --tags=login_csv        # Escenarios alimentados desde CSV
```
behave se ejecuta por separado, **no** hay una funcion para dispararla desde conftest.py

Los marcadores registrados en `pytest.ini` son `smoke`, `exception`, `login`, `productos`, `carrito`, `api`, `e2e` y `regresion`. Su registro no implica que todos tengan pruebas asociadas.

`tests/saucedemo_test.py` queda fuera de la ejecución automática habitual. Puede ejecutarse de forma explícita:

```powershell
pytest tests/saucedemo_test.py
```
## Ejecución de escenarios BDD

Behave se ejecuta por separado de pytest:

```powershell
behave                              # Todos los escenarios
behave features/login.feature       # Feature de login
behave --tags=login_csv              # Scenario Outline alimentado desde CSV
```


### Fixtures

Las fixtures principales de `conftest.py` son:

| Fixture | Responsabilidad |
| --- | --- |
| `driver` | Crear una instancia de Firefox por prueba y cerrarla al finalizar. |
| `usuario_logeado` | Iniciar sesión y restablecer el estado de SauceDemo. |
| `inv3Prods` | Preparar un inventario con tres productos agregados al carrito. |
| `base_url` y `headers` | Proporcionar la URL base y los encabezados de ReqRes. |
| `posts_url` y `post_by_id_url` | Construir las URLs de JSONPlaceholder. |
| `created_post` | Crear un post para las pruebas e intentar eliminarlo al finalizar. |


## Evidencias: Reportes, capturas y logs

| Evidencia | Ubicación y comportamiento |
| --- | --- |
| Reporte HTML de pytest | `reports/<fecha_hora>_reporte.html`, generado automáticamente en cada ejecución normal. |
| Capturas de pytest | Integradas en el HTML cuando falla la fase de ejecución de una prueba que dispone de la fixture `driver`. |
| Capturas de Behave | Archivos PNG en `reports/screens/` cuando falla un paso. |
| Logs | Archivos `logs/suite_<fecha-hora>.log` con fecha, nivel, función y mensaje. |

El reporte de pytest incluye una columna con la URL asociada al caso cuando está disponible. Se configura como HTML autocontenido para facilitar su consulta y distribución.

`pytest --collect-only` desactiva la generación del reporte HTML. El reporte de pytest no incluye los resultados de Behave.



## Consideraciones y fallos conocidos

- **Fallo de login preparado para generar evidencia:** la fila de `locked_out_user` en `datos/login.csv` incluye un texto adicional en el resultado esperado. Esto provoca una diferencia con el mensaje de la aplicación y permite probar las capturas. Afecta tanto a pytest como a Behave.
- **Validación adicional en JSONPlaceholder:** `test_crear_usuario` exige la clave `dale_perry` en la respuesta. Al igual que en elpunto anterior es para forzar la aparicion de una FALLA.
- **Configuración de ReqRes:** el encabezado `x-api-key` está definido en la fixture `headers` de `conftest.py`. No hay una lectura de variables de entorno implementada actualmente; revisar el fixture para cambiar la clave.
- **Reintentos:** la consulta de usuario de ReqRes tiene configurados hasta tres reintentos con cinco segundos de espera. Los reintentos globales de `pytest.ini` están comentados.
