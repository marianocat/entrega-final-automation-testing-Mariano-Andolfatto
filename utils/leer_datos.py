import csv


def leer_csv(ruta):
    """
    Lee un archivo CSV y devuelve su contenido como una lista de diccionarios.

    :param ruta: Ruta al archivo CSV.
    :return: Lista de diccionarios que representan las filas del archivo CSV.
    """
    datos = []
    with open(ruta, mode='r', newline='', encoding='utf-8') as archivo_csv:
        lector = csv.DictReader(archivo_csv)
        for fila in lector:
            datos.append((fila["usuario"], fila["clave"], fila["resultado"]))
    return datos

def leer_json(ruta):
    """
    Lee un archivo JSON y devuelve su contenido como un diccionario.

    :param ruta: Ruta al archivo JSON.
    :return: Diccionario que representa el contenido del archivo JSON.
    """
    import json
    with open(ruta, 'r', encoding='utf-8') as archivo_json:
        datos = json.load(archivo_json)
    return datos


# x=leer_json("./datos/productos.json")  
# print(x)  
