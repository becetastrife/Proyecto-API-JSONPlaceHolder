import requests
from auxiliares import users_url

TIMEOUT = 10

def es_respuesta_exitosa(respuesta) -> bool:
    return 200 <= respuesta.status_code < 300

def solicitud(metodo: str, url: str, payload: dict | None = None):
    try:
        respuesta = requests.request(metodo, url, json=payload, timeout=TIMEOUT)
        if not es_respuesta_exitosa(respuesta):
            return False, f"Error HTTP {respuesta.status_code} al comunicarse con la API. "
        
        if not respuesta.text.strip():
            return True, {}
        
        return True, respuesta.json()
    except requests.exceptions.Timeout:
        return False, "Tiempo de espera agotado al consultar con la API. "
    except requests.exceptions.ConnectionError:
        return False, "No se pudo conectar con la API. Revisa tu conexion. "
    except requests.exceptions.RequestException as exc:
        return False, f"Error de red inesperado. {exc}"
    except ValueError:
        return False, "La respuesta de la API no tiene formato JSON valido. "
    
def construir_payload_usuario(
    name: str,
    username: str,
    email: str,
    phone: str = "",
    website: str = "",
    street: str = "",
    city: str = "",
    company_name: str = "",
    user_id: int | None = None,
) -> dict:
    payload = {
        "name": name,
        "username": username,
        "email": email,
        "phone": phone,
        "website": website,
        "address": {
            "street": street,
            "city": city,
        },
        "company": {
            "name": company_name,
        },
    }
    if user_id is not None:
        payload["id"] = user_id
    return payload

def listar_user():
    return solicitud("GET", users_url)

def buscar_user_por_id(user_id: int):
    return solicitud("GET", f"{users_url}/{user_id}")

def crear_user(
    name: str,
    username: str,
    email: str,
    phone: str = "",
    website: str = "",
    street: str = "",
    city: str = "",
    company_name: str = "",
):
    payload = construir_payload_usuario(
        name=name,
        username=username,
        email=email,
        phone=phone,
        website=website,
        street=street,
        city=city,
        company_name=company_name,
        
    )
    return solicitud("POST", users_url, payload=payload)

def actualizar_user(
    user_id: int,
    name: str,
    username: str, 
    email: str,
    phone: str = "",
    website: str = "",
    street: str = "",
    city: str = "",
    company_name: str = "",
    
):
    payload = construir_payload_usuario(
        name=name,
        username=username,
        email=email,
        phone=phone,
        website=website,
        street=street,
        city=city,
        company_name=company_name,
        user_id=user_id,
        
    )
    return solicitud("PUT", f"{users_url}/{user_id}", payload=payload)

def eliminar_user(user_id: int):
    ok, _ = solicitud("DELETE", f"{users_url}/{user_id}")
    if not ok:
        return False, f"No se pudo eliminar el usuario con ID {user_id}. "
    return True, f"Usuario con ID {user_id} eliminado correctamente."




    

    
    
