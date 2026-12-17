import requests

URL_TODOS = 'https://jsonplaceholder.typicode.com/todos'

def listar_todos(timeout: int = 10):
    try:
        respuesta = requests.get(URL_TODOS, timeout=timeout)
        respuesta.raise_for_status()
        return True, respuesta.json()
    except requests.RequestException as error:
        return False, f"Error al obtener las tareas: {error}"
    
def buscar_todo_por_id(todo_id: int, timeout: int = 10):
    try:
        respuesta = requests.get(f"{URL_TODOS}/{todo_id}", timeout=timeout)
        if respuesta.status_code == 404:
            return False, f"No se encontro ninguna tarea con ID {todo_id}."
        respuesta.raise_for_status()
        datos = respuesta.json()
        if not datos:
            return False, f"No se encontro ninguna tarea con ID {todo_id}."
        return True, datos
    except requests.RequestException as error:
        return False, f"Error al buscar la tarea: {error}"
    
def crear_todo(user_id: int, title: str, completed: bool, timeout: int = 10):
    payload = {
        "userId": user_id,
        "title": title,
        "completed": completed,
    }
        
    try:
        respuesta = requests.post(URL_TODOS, json=payload, timeout=timeout)
        respuesta.raise_for_status()
        return True, respuesta.json()
    except requests.RequestException as error:
        return False, f"Error al crear la tarea: {error}"
    
def actualizar_todo(todo_id: int, user_id: int, title: str, completed: bool, timeout: int = 10):
    payload = {
        "id": todo_id, 
        "userId": user_id,
        "title": title, 
        "completed": completed,
        
    }
    
    try:
        respuesta = requests.put(f"{URL_TODOS}/{todo_id}", json=payload, timeout=timeout)
        respuesta.raise_for_status()
        return True, respuesta.json()
    except requests.RequestException as error:
        return False, f"Error al actualizar la tarea: {error}"
    
def eliminar_todo(todo_id: int, timeout: int = 10):
    try:
        respuesta = requests.delete(f"{URL_TODOS}/{todo_id}", timeout=timeout)
        respuesta.raise_for_status()
        return True, f"Tarea con ID {todo_id} eliminado correctamente."
    except requests.RequestException as error:
        return False, f"Error al eliminar la tarea: {error}"
    

""""" //// FUNCIONES CRUD //// """""


