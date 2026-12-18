"Operaciones de negocio para recurso de albums de JSONPlaceHolder"

import requests 
from auxiliares.urls import albums_url

TIMEOUT = 10

def es_respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300

def get_albums():
    try:
        respuesta = requests.get(albums_url,timeout=TIMEOUT)
        if not es_respuesta_exitosa(respuesta):
            return False, f"No se pudo obtener los albumes (HTTP {respuesta.status_code}.)"
        if not respuesta.content:
            return True, []
        return True, respuesta.json()
    except requests.RequestException as error:
        return False, f"Error de conexion al obtener albumes: {error}"

def get_album_by_id(album_id):
    try:
        respuesta = requests.get(f"{albums_url}/{album_id}", timeout=TIMEOUT)
        if not es_respuesta_exitosa(respuesta):
            return False, f"No se pudo obtener el album {album_id} (HTTP {respuesta.status_code}.)"
        if not respuesta.content:
            return False, f"la API no devolvio el album {album_id}."
        datos = respuesta.json()
        if not datos:
            return False, f"No se encontro el album {album_id}."
        return True, datos
    except requests.RequestException as error:
        return False, f"Error de conexion al buscar el album {album_id}: {error}"    
    

def post_albums(user_id, title):
    album = {
        "userId": user_id, 
        "title": title,
    }
    try: 
        respuesta = requests.post(albums_url, json=album, timeout=TIMEOUT)
        if not es_respuesta_exitosa(respuesta):
            return False, f"No se pudo crear el album (HTTP {respuesta.status_code}.)"
        datos = respuesta.json() if respuesta.content else {}
        return True, datos
    except requests.RequestException as error:
        return False, f"Error de conexion al crear el album: {error}"
          
def update_album(album_id, user_id, title):
    album = {
        "id": album_id,
        "userId": user_id,
        "title": title,
    }
    try:
        respuesta = requests.put(f"{albums_url}/{album_id}", json=album, timeout=TIMEOUT)
        if not es_respuesta_exitosa(respuesta):
            return False, f"No se pudo actualizar el album {album_id} (HTTP {respuesta.status_code})."
        datos = respuesta.json() if respuesta.content else {}
        return True, datos
    except requests.RequestException as error:
        return False, f"Error de conexion al actualizar el album {album_id}: {error}"
    
    
            
def delete_album(album_id):
    try:
        respuesta = requests.delete(f"{albums_url}/{album_id}", timeout=TIMEOUT)
        if not es_respuesta_exitosa(respuesta):
            return False, f"No se pudo eliminar el album {album_id} (HTTP {respuesta.status_code})"
        return True, f"Album {album_id} eliminado con exito."
    except requests.RequestException as error:
        return False, f"Error de conexion al eliminar el album {album_id}: {error}"
    
    
       
        

        
        