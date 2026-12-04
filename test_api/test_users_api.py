import requests
import pytest
from utils.logger import logger

@pytest.mark.api
def test_obtener_usuario(base_url, headers, request):
    try:
        url = base_url+"/users/7"
        response = requests.get(url, headers=headers)
        request.node.page_url = url

        #nivel 1: validar codigo de estado
        assert response.status_code == 200, f"Error: {response.status_code} - {response.text}"
        #nivel 2: validar tipo de contenido
        assert "application/json" in response.headers['Content-Type'] , f"Error: {response.headers['Content-Type']}"

        #nivel 3: validar estructura de la respuesta
        data = response.json()
        
        assert isinstance(data, dict), f"Error: {data} - No es un diccionario"
        assert "data" in data, f"Error: {data} - No contiene la clave 'data'"
        assert isinstance(data["data"], dict), f"Error: {data['data']} - No es un diccionario"

        assert {'id', 'email', 'first_name', 'last_name'} <= set(data["data"].keys()), f"Error: {{data['data'].keys()}} - No contiene todas las claves esperadas"

        #nivel 4: validar contenido
        assert data["data"]["id"] == 7, f"Error: {data['data']['id']} - No es el id esperado"
        assert data["data"]["email"] == "michael.lawson@reqres.in", f"Error: {data['data']['email']} - No es el email esperado"
        assert data["data"]["first_name"] == "Michael", f"Error: {data['data']['first_name']} - No es el nombre esperado"
        assert data["data"]["last_name"] == "Lawson", f"Error: {data['data']['last_name']} - No es el apellido esperado"

        #nivel 5: validar tiempo de respuesta
        assert response.elapsed.total_seconds() < 2, f"Error: {response.elapsed.total_seconds()} - Tiempo de respuesta mayor a 2 segundo"
    except AssertionError:
        raise
    except Exception:
        logger.exception("Error en obtener usuario de reqres.")
        raise

@pytest.mark.api
def test_create_user(base_url, headers, request): 
    try:
        url = base_url+"/users"
        request.node.page_url = url #guardo la URL en el reporte

        payload = {
            "email":"PepeGarcia@mail.com",
            "first_name":"Pepe",
            "last_name":"Garcia"
        }
        response = requests.post(url, json=payload, headers=headers) 


        new_user = response.json() 
        
        #nivel 1: validar codigo de estado
        assert response.status_code == 201  # Created 
        #nivel 2: validar tipo de contenido
        assert "application/json" in response.headers['Content-Type'] , f"Error: {response.headers['Content-Type']}"

        #nivel 3: validar estructura de la respuesta
        assert {"email", "first_name", "last_name", "id"} <= set(new_user.keys()), f"Error: {new_user.keys()} - No contiene todas las claves esperadas"

        #nivel 4: validar contenido
        assert new_user['email'] == payload['email'], f"Error: {new_user['email']} - No es el email esperado"
        assert new_user['first_name'] == payload['first_name'], f"Error: {new_user['first_name']} - No es el nombre esperado"
        assert new_user['last_name'] == payload['last_name'], f"Error: {new_user['last_name']} - No es el apellido esperado"

        #nivel 5: validar tiempo de respuesta
        assert response.elapsed.total_seconds() < 2, f"Error: {response.elapsed.total_seconds()} - Tiempo de respuesta mayor a 2 segundo"
    except AssertionError:
        raise
    except Exception:
        logger.exception("Error en crear usuario de reqres.")
        raise

@pytest.mark.api
def test_delete_user(base_url, headers, request):
    try:
        url = base_url+"/users/7"
        request.node.page_url = url #guardo la URL en el reporte

        response = requests.delete(url, headers=headers)
        
        #nivel 1: validar codigo de estado
        assert response.status_code == 204, f"Error: {response.status_code} - {response.text}"
        #nivel 2: validar tipo de contenido
        assert "Content-Type" not in response.headers

        #nivel 3: validar estructura de la respuesta
        assert len(response.content) == 0, f"Error: {response.text} - La respuesta no es vacía"

        #nivel 5: validar tiempo de respuesta
        assert response.elapsed.total_seconds() < 2, f"Error: {response.elapsed.total_seconds()} - Tiempo de respuesta mayor a 2 segundo"
    except AssertionError:
        raise
    except Exception:
        logger.exception("Error en eliminar usuario de reqres.")
        raise
