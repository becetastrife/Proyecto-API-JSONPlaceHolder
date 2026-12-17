from prettytable import PrettyTable
from negocio.negocio_todos import (
    listar_todos,
    buscar_todo_por_id,
    crear_todo,
    actualizar_todo,
    eliminar_todo,
)

def recortar(texto: str, limite: int = 45) -> str:
    limpio = str(texto).replace("\n", " ").strip()
    if len(limpio) <= limite:
        return limpio
    return limpio[: limite - 3] + "..."


def pedir_entero(mensaje: str) -> int | None:
    valor = input(mensaje).strip()
    if not valor.isdigit():
        print("Debes ingresar un numero entero valido.")
        return None
    return int(valor)


def pedir_booleano(mensaje: str) -> bool | None:
    while True:
        resp = input(f"{mensaje} (s/n o 1/0): ").strip().lower()
        if resp in ("s", "si", "sí", "1", "true"):
            return True
        if resp in ("n", "no", "0", "false"):
            return False
        print("Entrada no valida. Escribe s/n o 1/0.")

        
""""" //// FUNCIONES CRUD //// """""

def listar_todos_ui():
    ok, resultado = listar_todos()
    if not ok:
        print(resultado)
        return
    
    tabla = PrettyTable()
    tabla.field_names = ["ID", "User ID", "Titulo", "Completado"]
    for item in resultado: 
        estado = "si" if item.get("completed") else "No"
        tabla.add_row([
            item.get("id"),
            item.get("userId"),
            recortar(item.get("title", ""), 50),
            estado,
                              
        ])
    print(tabla)
    
def buscar_todo_ui():
    todo_id = pedir_entero("Ingrese el ID de la tarea: ")
    if todo_id is None:
        return
    
    ok, resultado = buscar_todo_por_id(todo_id)
    if not ok:
        print(resultado)
        return
    
    tabla = PrettyTable()
    tabla.field_names = ["ID", "User ID", "Titulo", "Completado"]
    tabla.add_row([
        resultado.get("id"),
        resultado.get("userId"),
        resultado.get("title", ""),
        "si" if resultado.get("completed") else "no"
        
    ])
    print(tabla)
    
def crear_todo_ui():
    user_id = pedir_entero("Ingrese el ID de usuario: ")
    if user_id is None:
        return
    
    title = input("Ingrese el titulo de la tarea: ").strip()
    if not title:
        print("El titulo no puede estar vacio.")
        return
    
    completed = pedir_booleano("¿Esta completada?")
    if completed is None:
        return
    
    ok, resultado= crear_todo(user_id, title, completed)
    if not ok:
        print(resultado)
        return
    
    print(f"Tarea creada con exito (ID asignado: {resultado.get('id')}),")
    
def actualizar_todo_ui():
    todo_id = pedir_entero("Ingrese el ID de la tarea a actualizar: ")
    if todo_id is None:
        return
    
    user_id = pedir_entero("Ingrese el nuevo ID de usuario: ")
    if user_id is None:
        return
    
    title = input("Ingrese el nuevo titulo: ").strip()
    if not title:
        print("El titulo no puede estar vacio.")
        return
    
    completed = pedir_booleano("¿Esta completado?")
    if completed is None:
        return
    
    ok, resultado = actualizar_todo(todo_id, user_id, title, completed)
    if not ok:
        print(resultado)
        return
    
    print(f"Tarea actualizada con exito (ID: {resultado.get('id')}),")
    
def eliminar_todo_ui():
    todo_id = pedir_entero("Ingrese el ID de la tarea a eliminar: ")
    if todo_id is None:
        return
    
    ok, resultado = eliminar_todo(todo_id)
    if not ok:
        print(resultado)
        return
    
    print(resultado)

def menu_todos():
    while True:
        print("\n--- MENU TODOS ---")
        print("1. Listar tareas")
        print("2. Buscar tarea por ID")
        print("3. Crear tarea")
        print("4. Actualizar tarea")
        print("5. Eliminar tarea")
        print("0. Volver")

        opcion = input("Selecciona una opcion: ").strip()
        if opcion == "1":
            listar_todos_ui()
        elif opcion == "2":
            buscar_todo_ui()
        elif opcion == "3":
            crear_todo_ui()
        elif opcion == "4":
            actualizar_todo_ui()
        elif opcion == "5":
            eliminar_todo_ui()
        elif opcion == "0":
            break
        else:
            print("Opcion no valida.")