"Operaciones de negocio para recurso de albums de JSONPlaceHolder"

import requests 
from prettytable import PrettyTable
from auxiliares.urls import albums_url

def respuesta_exitosa(respuesta):
    "muestra si el codigo HTTP es una respuesta exitosa"
    return 200 <= respuesta.status_code < 300

def get_albums(tabla: PrettyTable):
    "carga los albumes de la tabla recibida y se devuelve"
    respuesta = requests.get(albums_url)
    
    ""
    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ["id", "Id Usuario", "Título"]
        tabla.max_width = {
            "Id": 10,
            "Id Usuario": 12,
            "Título": 60,
        }
        
        for album in respuesta.json():
            tabla.add_row([album["id"], album["userId"], album["title"]])
    elif respuesta_exitosa(respuesta):
        print("La API no devolvio albumes.")
    else:
        print("No se pudo obtener albumes.")
        
    return tabla 
        
def get_album_by_id(album_id):
    respuesta = requests.get (f"{albums_url}/{album_id}")
    
    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta_exitosa(respuesta):
        print(f"la API no pudo devolver el album {album_id}.")
    else:
        print(f"No se pudo obtener el album {album_id}.")
        
    return None

def post_albums(user_id, title):
    album = {
        "userId": user_id, 
        "title": title,
    }
    try: 
        respuesta = requests.post(albums_url, json=album, timeout=10)
    except requests.RequestException as error:
        print(f"Error de conexion al crear el album: {error}")
        return
            
    if respuesta_exitosa(respuesta):
        print("Album creado con exito:")
        if respuesta.content:
            print(f"info del Album: {respuesta.json()}")
        else:
            print("la API respondio sin contenido adicional.")
    else:
        print(f"No se pudo crear el album (codigo HTTP {respuesta.status_code}).")
            
            
def update_album(album_id, user_id, title):
    album = {
        "userId": user_id,
        "title": title,
    }
    respuesta = requests.put(f"{albums_url}/{album_id}", json=album)
    
    if respuesta_exitosa(respuesta):
        print("Album actualizado con exito")
        if respuesta.content:
            print(f"Info del Album: {respuesta.json()}")
            
def delete_album(album_id):
    respuesta = requests.delete(f"{albums_url}/{album_id}")
    
    if respuesta_exitosa(respuesta):
        print(f"Album {album_id} eliminado con exito.")
    else:
        print("No se pudo eliminar el album.")
        
        
        