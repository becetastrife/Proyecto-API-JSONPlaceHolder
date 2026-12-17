import requests

URL_COMMENTS = "https://jsonplaceholder.typicode.com/comments"

def listar_comentarios():
    try:
        respuesta = requests.get(URL_COMMENTS, timeout=10)
        if respuesta.status_code == 200:
            return respuesta.json()
        return None
    except requests.RequestException:
        return None
    
def buscar_comentario_por_id(id_comentario):
    try:
        respuesta = requests.get(f"{URL_COMMENTS}/{id_comentario}", timeout=10)
        if respuesta.status_code == 200:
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
    respuesta = requests.post(URL_COMMENTS, json=datos, timeout=10)
    if respuesta.status_code == 201:
           return respuesta.json()
    return None
   
def actualizar_comentario(id_comentario, post_id, name, email, body):
    datos = {
        "id": id_comentario,
        "postId": post_id,
        "name": name,
        "email": email,
        "body": body,
    }
    respuesta = requests.put(f"{URL_COMMENTS}/{id_comentario}", json=datos, timeout=10)
    if respuesta.status_code == 200:
        return respuesta.json()
    return None

def eliminar_comentario(id_comentario):
    respuesta = requests.delete(f"{URL_COMMENTS}/{id_comentario}", timeout=10)
    return respuesta.status_code in (200, 204)
   


