import requests 
from auxiliares import photos_url

TIMEOUT = 10

def es_respuesta_exitosa(respuesta) -> bool:
    """Indica si el código HTTP pertenece al rango 2xx."""
    return 200 <= respuesta.status_code < 300

def solicitud(metodo: str, url: str, payload: dict | None = None):
    try:
        respuesta = requests.request(metodo, url, json=payload, timeout=TIMEOUT)
        if not es_respuesta_exitosa(respuesta):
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
    return solicitud("GET", photos_url)

def buscar_photos_por_id(photo_id: int):
    return solicitud("GET", f"{photos_url}/{photo_id}")

def crear_photo(album_id: int, title: str, url: str, thumbnail_url: str | None = None):
    payload = {
        "albumId": album_id,
        "title": title, 
        "url": url, 
        "thumbnailUrl": thumbnail_url or url,

    }
    return solicitud("POST", photos_url, payload=payload)

def actualizar_photo(photo_id: int, album_id: int, title: str, url: str, thumbnail_url: str | None = None):
    payload = {
        "id": photo_id,
        "albumId": album_id,
        "title": title,
        "url": url,
        "thumbnailUrl": thumbnail_url or url,
        
    }
    return solicitud("PUT", f"{photos_url}/{photo_id}", payload=payload)

def eliminar_photo(photo_id: int):
    ok, data = solicitud("DELETE", f"{photos_url}/{photo_id}")
    if not ok:
        return False, data
    return True, f"Foto con ID {photo_id} eliminado correctamente. "




    
        