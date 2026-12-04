import pytest
import requests
from conftest import created_post
from utils.logger import logger
import pytest_check as check

@pytest.mark.api
@pytest.mark.smoke
def test_obtener_usuario(post_by_id_url, request):
    try:
        url = post_by_id_url(1)

        logger.info(f"Obteniendo usuario con ID 1 desde la URL: {url}")
        response = requests.get(url)
        
        logger.info(f"Guardando URL en request para usarla en el reporte")
        request.node.page_url = url

        #nivel 1: validar codigo de estado
        logger.info(f"Validando código de estado: {response.status_code}")
        check.equal(response.status_code, 200)

        #nivel 2: validar tipo de contenido
        logger.info(f"Validando tipo de contenido: {response.headers['Content-Type']}")
        assert "application/json" in response.headers['Content-Type'] , f"Error: {response.headers['Content-Type']}"

        #nivel 3: validar estructura de la respuesta
        logger.info(f"Validando estructura de la respuesta JSON")
        data = response.json()
        assert {'userId', 'id', 'title', 'body'} <= set(data.keys()), f"Error: {{data.keys()}} - No contiene todas las claves esperadas"
    except AssertionError: #esto es para no loguear las fallas de los asserts como errores inesperados de la prueba. (estos igual los agarra pytest)
            raise
    except Exception:
        logger.exception(f"Error en el test de obtener usuario de api jsonplaceholder.")
        raise
    
@pytest.mark.api
@pytest.mark.e2e
def test_crear_usuario(post_by_id_url, created_post, request):
    try:
        logger.info(f"Obteniendo post creado con el fixture created_post")
        data = created_post.json()
        post_id = data['id']

        logger.info(f"Post creado con ID: {post_id}")
        #nivel 1: validar codigo de estado
        assert data['id'] is not None, f"Error: {data['id']} - No se creo el post correctamente"

        logger.info(f"Validando tipo de contenido")
        #nivel 2: validar tipo de contenido
        assert "application/json" in created_post.headers['Content-Type'] , f"Error: {created_post.headers['Content-Type']}"

        logger.info(f"Validando estructura de la respuesta JSON")
        #nivel 3: validar estructura de la respuesta
        check.is_true({'userId', 'id', 'title', 'body', 'dale_perry'} <= set(data.keys()), f"Error: {{data.keys()}} - No contiene todas las claves esperadas")

        logger.info(f"Validando contenido del post creado")
        #nivel 4: validar contenido
        check.equal(data['title'], "Post para testing", f"Error: {data['title']} - No es el titulo esperado")
        check.equal(data['body'], "Contenido de prueba", f"Error: {data['body']} - No es el body esperado")
        check.equal(data['userId'], 1, f"Error: {data['userId']} - No es el userId esperado")

        logger.info(f"Preparando prueba de actualizacion del post con ID: {post_id}")
    ###UPDATE POST
        update_payload = {'title': 'Título actualizado'}
        url = post_by_id_url(post_id)

        logger.info(f"Guardando URL en request para usarla en el reporte")
        request.node.page_url = url #guardo la URL en el reporte

        logger.info(f"Actualizando post con ID: {post_id} con payload: {update_payload}")
        response = requests.patch(url, json=update_payload)

        logger.info(f"Validando respuesta de la actualización del post")
        #nivel 1: validar codigo de estado
        check.equal(response.status_code, 200, f"Error: {response.status_code} - {response.text}")
        #nivel 2: validar tipo de contenido
        assert "application/json" in response.headers['Content-Type'] , f"Error: {response.headers['Content-Type']}"
        #nivel 3: validar estructura de la respuesta
        assert {'title'} <= set(response.json().keys()), f"Error: {{response.json().keys()}} - No contiene todas las claves esperadas"
        #nivel 4: validar contenido
        assert response.json()['title'] == 'Título actualizado', f"Error: {response.json()['title']} - No es el titulo esperado"
        

    ###DELETE POST
        url = post_by_id_url(post_id)
        logger.info(f"Preparando prueba de eliminación del post con ID: {post_id}")
        request.node.page_url = url #guardo la URL en el reporte

        logger.info(f"Eliminando post con ID: {post_id} desde la URL: {url}")
        response = requests.delete(url)

        logger.info(f"Validando respuesta de la eliminación del post")
        #nivel 1: validar codigo de estado
        check.equal(response.status_code, 200, f"Error: {response.status_code} - {response.text}")
        #nivel 3: validar estructura de la respuesta
        check.equal(len(response.json()), 0, f"Error: {response.text} - La respuesta no es vacía")
        #nivel 5: validar tiempo de respuesta
        check.less(response.elapsed.total_seconds(), 3, f"Error: {response.elapsed.total_seconds()} - Tiempo de respuesta mayor a 3 segundos para CRUD")

    except AssertionError: #esto es para no loguear las fallas de los asserts como errores inesperados de la prueba. (estos igual los agarra pytest)
            raise
    except Exception:
        logger.exception(f"Error en prueba de ciclo de vida de post.")
        raise