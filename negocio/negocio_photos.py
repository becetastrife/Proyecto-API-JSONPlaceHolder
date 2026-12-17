import requests 

URL_PHOTOS = 'https://jsonplaceholder.typicode.com/photos'

TIMEOUT = 10

def solicitud(metodo: str, url: str, payload: dict | None = None):
    try:
        respuesta = requests.request(metodo, url, json=payload, timeout=TIMEOUT)
        if respuesta.status_code not in (200, 201):
            return False, f"Error HTTP {respuesta.status_code} al comunicarse con la API."
        
        if not respuesta.text.strip():
            return True, {}
        
        return True, respuesta.json()
    except requests.exceptions.Timeout:
        return False, "Tiempo de espera agotado al consultar la API."
    except requests.exceptions.ConnectionError:
        return False, "No se pudo conectar con la API. Revisa tu conexion."
    except requests.exceptions.RequestException as exc:
        return False, f"Error de red inesperado: {exc}"
    except ValueError:
        return False, "La respuesta de la API no tiene formato JSON valido."
    
def listar_photos():
    return solicitud("GET", URL_PHOTOS)

def buscar_photos_por_id(photo_id: int):
    return solicitud("GET", f"{URL_PHOTOS}/{photo_id}")

def crear_photo(album_id: int, title: str, url: str, thumbnail_url: str | None = None):
    payload = {
        "albumId": album_id,
        "title": title, 
        "url": url, 
        "thumbnailUrl": thumbnail_url or url,

    }
    return solicitud("POST", URL_PHOTOS, payload=payload)

def actualizar_photo(photo_id: int, album_id: int, title: str, url: str, thumbnail_url: str | None = None):
    payload = {
        "id": photo_id,
        "albumId": album_id,
        "title": title,
        "url": url,
        "thumbnailUrl": thumbnail_url or url,
        
    }
    return solicitud("PUT", f"{URL_PHOTOS}/{photo_id}", payload=payload)

def eliminar_photo(photo_id: int):
    ok, data = solicitud("DELETE", f"{URL_PHOTOS}/{photo_id}")
    if not ok:
        return False, data
    return True, f"Foto con ID {photo_id} eliminado correctamente. "




    
        