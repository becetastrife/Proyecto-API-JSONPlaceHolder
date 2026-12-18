from prettytable import PrettyTable
from negocio.negocio_comments import (
    listar_comentarios,
    buscar_comentario_por_id,
    crear_comentario,
    actualizar_comentario,
    eliminar_comentario,
)

def recortar(texto, limite=45):
    texto = str(texto).replace("\n", " ").strip()
    if len(texto) > limite:
        return texto[:limite] + "..."
    return texto

def mostrar_comentarios():
    comentarios = listar_comentarios()
    if comentarios is None:
        print("No se pudo obtener los comentarios.")
        return
    
    if len(comentarios) == 0:
        print("No hay comentarios disponibles.")
        return
    
    tabla = PrettyTable()
    tabla.field_names = ["ID", "Post ID", "Nombre", "Correo", "Comentario"]
    
    for comentario in comentarios:
        tabla.add_row([
            comentario.get("id"),
            comentario.get("postId"),
            recortar(comentario.get("name", ""), 30),
            recortar(comentario.get("email", ""), 28),
            recortar(comentario.get("body", ""), 45),
        ])
        
    print(tabla)
    
def mostrar_comentario_por_id():
    entrada = input("Ingresa el ID del comentario: ").strip()
    if not entrada.isdigit():
        print("Debes ingresar un numero valido.")
        return
    
    comentario = buscar_comentario_por_id(int(entrada))
    if not comentario or not comentario.get("id"):
        print("No se encontro un comentario con ese ID. ")
        return 
    
    tabla = PrettyTable()
    tabla.field_names = ["ID", "Post ID", "Nombre", "Correo", "Comentario"]
    tabla.add_row([
        comentario.get("id"),
        comentario.get("postId"),
        comentario.get("name"),
        comentario.get("email"),
        recortar(comentario.get("body", ""), 60)
    ])
    
    print(tabla)
    
def crear_comentario_ui():
    post_id_str = input("Ingrese el ID del post:" ).strip()
    if not post_id_str.isdigit():
        print("el ID del post debe ser un numero valido.")
        return 
    
    name = input("Ingrese el nombre o titulo: ").strip()
    email = input("Ingresa al correo: ").strip()
    body = input("Ingrese el comentario: ").strip()
    
    if not name or not email or not body:
        print("Nombre, correo y comentario no pueden estar vacios. ")
        return
    
    creado = crear_comentario(int(post_id_str), name, email, body)
    if not creado:
        print("No se pudo crear el comentario. ")
        return
    
    print(f"Comentario creado con exito (ID asignado: {creado.get('id')}).")
    
def actualizar_comentario_ui():
    id_str = input("Ingrese el ID del comentario a actualizar: ").strip()
    post_id_str = input("Ingresa el nuevo ID del post: ").strip()
    if not id_str.isdigit() or not post_id_str.isdigit():
        print("los IDs deben ser numeros validos. ")
        return
    
    name = input("Nuevo nombre o titulo: ").strip()
    email = input("Nuevo correo: ").strip()
    body = input("Nuevo comentario: ").strip()
    
    if not name or not email or not body:
        print("Nombre, correo y comentario no pueden estar vacios. ")
        return
    
    actualizado = actualizar_comentario(int(id_str), int(post_id_str), name, email, body)
    if not actualizado:
        print("No se pudo actualizar el comentario. ")
        return
    
    print(f"Comentario {actualizado.get('id', id_str)} actualizado correctamente. ")
    
def eliminar_comentario_ui():
    id_str = input("Ingrese el ID del comentario a eliminar: ").strip()
    if not id_str.isdigit():
        print("Debes ingresar un numero valido. ")
        return
    
    eliminado = eliminar_comentario(int(id_str))
    if not eliminado:
        print("No se pudo eliminar el comentario")
        return
    
    print(f"Comentario {id_str} eliminado correctamente. ")
    
def menu_comments():
    while True:
        print("\n--- MENU COMMENTS ---")
        print("1. Listar comentarios")
        print("2. Buscar comentario por ID")
        print("3. Crear comentario")
        print("4. Actualizar comentario")
        print("5. Eliminar comentario")
        print("0. Volver")

        opcion = input("Selecciona una opcion: ").strip()

        if opcion == "1":
            mostrar_comentarios()
        elif opcion == "2":
            mostrar_comentario_por_id()
        elif opcion == "3":
            crear_comentario_ui()
        elif opcion == "4":
            actualizar_comentario_ui()
        elif opcion == "5":
            eliminar_comentario_ui()
        elif opcion == "0":
            break
        else:
            print("Opcion no valida.")
        
    
