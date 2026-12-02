import pytest
import requests

from conftest import driver

@pytest.mark.api
@pytest.mark.smoke
def test_obtener_usuario(post_by_id_url, request):
    url = post_by_id_url(1)

    response = requests.get(url)
    
    request.node.page_url = url

    #nivel 1: validar codigo de estado
    assert response.status_code == 200

    #nivel 2: validar tipo de contenido
    assert "application/json" in response.headers['Content-Type'] , f"Error: {response.headers['Content-Type']}"

    #nivel 3: validar estructura de la respuesta
    data = response.json()
    assert {'userId', 'id', 'title', 'body'} <= set(data.keys()), f"Error: {{data.keys()}} - No contiene todas las claves esperadas"

@pytest.mark.api
@pytest.mark.e2e
def test_crear_usuario(posts_url, post_by_id_url, created_post, request):

    data = created_post.json()
    post_id = data['id']
    #nivel 1: validar codigo de estado
    assert data['id'] is not None, f"Error: {data['id']} - No se creo el post correctamente"

    #nivel 2: validar tipo de contenido
    assert "application/json" in created_post.headers['Content-Type'] , f"Error: {created_post.headers['Content-Type']}"

    #nivel 3: validar estructura de la respuesta
    assert {'userId', 'id', 'title', 'body'} <= set(data.keys()), f"Error: {{data.keys()}} - No contiene todas las claves esperadas"

    #nivel 4: validar contenido
    assert data['title'] == "Post para testing", f"Error: {data['title']} - No es el titulo esperado"
    assert data['body'] == "Contenido de prueba", f"Error: {data['body']} - No es el body esperado"
    assert data['userId'] == 1, f"Error: {data['userId']} - No es el userId esperado"

###UPDATE POST
    update_payload = {'title': 'Título actualizado'}
    url = post_by_id_url(post_id)
    request.node.page_url = url #guardo la URL en el reporte

    response = requests.patch(url, json=update_payload)


    #nivel 1: validar codigo de estado
    assert response.status_code == 200, f"Error: {response.status_code} - {response.text}"
    #nivel 2: validar tipo de contenido
    assert "application/json" in response.headers['Content-Type'] , f"Error: {response.headers['Content-Type']}"
    #nivel 3: validar estructura de la respuesta
    assert {'title'} <= set(response.json().keys()), f"Error: {{response.json().keys()}} - No contiene todas las claves esperadas"
    #nivel 4: validar contenido
    assert response.json()['title'] == 'Título actualizado', f"Error: {response.json()['title']} - No es el titulo esperado"
    

###DELETE POST
    url = post_by_id_url(post_id)
    request.node.page_url = url #guardo la URL en el reporte
    response = requests.delete(url)


    #nivel 1: validar codigo de estado
    assert response.status_code == 200, f"Error: {response.status_code} - {response.text}"
    #nivel 3: validar estructura de la respuesta
    assert len(response.json()) == 0, f"Error: {response.text} - La respuesta no es vacía"
    #nivel 5: validar tiempo de respuesta
    assert response.elapsed.total_seconds() < 3, f"Error: {response.elapsed.total_seconds()} - Tiempo de respuesta mayor a 3 segundos para CRUD"
