import requests
from auxiliares import comments_url

def es_respuesta_exitosa(respuesta) -> bool:
    return 200 <= respuesta.status_code < 300

def listar_comentarios():
    try:
        respuesta = requests.get(comments_url, timeout=10)
        if es_respuesta_exitosa(respuesta):
            return respuesta.json()
        return None
    except requests.RequestException:
        return None
    
def buscar_comentario_por_id(id_comentario):
    try:
        respuesta = requests.get(f"{comments_url}/{id_comentario}", timeout=10)
        if es_respuesta_exitosa(respuesta):
            return respuesta.json()
        return None
    except requests.RequestException:
        return None
    
""""" //// FUNCIONES CRUD //// """""

def crear_comentario(post_id, name, email, body):
    datos = {
        "postId": post_id,
        "name": name,
        "email": email,
        "body": body,
    }
    try:
        respuesta = requests.post(comments_url, json=datos, timeout=10)
        if es_respuesta_exitosa(respuesta):
            return respuesta.json()
        return None
    except requests.RequestException:
        return None
    
def actualizar_comentario(id_comentario, post_id, name, email, body):
    datos = {
        "id": id_comentario,
        "postId": post_id,
        "name": name,
        "email": email,
        "body": body,
    }
    try:
        respuesta = requests.put(f"{comments_url}/{id_comentario}", json=datos, timeout=10)
        if es_respuesta_exitosa(respuesta):
            return respuesta.json()
        return None
    except requests.RequestException:
        return None

def eliminar_comentario(id_comentario):
    try:
        respuesta = requests.delete(f"{comments_url}/{id_comentario}", timeout=10)
        return es_respuesta_exitosa(respuesta)
    except requests.RequestException:
        return False 
    
   


