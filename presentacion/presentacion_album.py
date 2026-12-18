from prettytable import PrettyTable
from negocio.negocio_albums import (
    
    get_albums,
    get_album_by_id,
    post_albums,
    update_album, 
    delete_album,
)

def pedir_entero(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor.isdigit() and int(valor) > 0:
            return int(valor)
        print("Ingrese un numero entero valido mayor a 0.")
        
def pedir_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("Este campo no puede quedar vacio.")
        
def mostrar_albums():
    ok, resultado = get_albums()
    if not ok:
        print(resultado)
        return
    if not resultado:
        print("la API no devolvio albumes")
        return
        
    tabla = PrettyTable()
    tabla.field_names = ["Id", "Id Usuario", "Titulo"]
    tabla.max_width = {
        "Id": 10,
        "Id Usuario": 12,
        "Titulo": 60,
    }
    
    for album in resultado:
        tabla.add_row ([album.get("id"), album.get("userId"), album.get("title")])
        
    print(tabla)
        
        
def mostrar_album_por_id():
    album_id = pedir_entero("ID del álbum: ")
    ok, album = get_album_by_id(album_id)
    if not ok:
        print(album)
        return
    if isinstance(album, dict) and album:
        tabla = PrettyTable()
        tabla.field_names = ["Id", "Id Usuario", "Titulo"]
        tabla.add_row([album.get("id"), album.get("userId"), album.get("title")])
        print(tabla)
        
def crear_album():
    user_id = pedir_entero("ID de usuario: ")
    title = pedir_texto("Título del álbum: ")
    ok, resultado = post_albums(user_id, title)
    if not ok:
        print(resultado)
        return
    print("Álbum creado con éxito.")
    if isinstance(resultado, dict) and resultado:
        print(f"Info del álbum: {resultado}")
    
def actualizar_album():
    album_id = pedir_entero("ID del álbum a actualizar: ")
    user_id = pedir_entero("Nuevo ID de usuario: ")
    title = pedir_texto("Nuevo título del álbum: ")
    ok, resultado = update_album(album_id, user_id, title)
    if not ok:
        print(resultado)
        return
    print("Álbum actualizado con éxito.")
    if isinstance(resultado, dict) and resultado:
        print(f"Info del álbum: {resultado}")
    
def eliminar_album():
    album_id = pedir_entero("ID del álbum a eliminar: ")
    ok, mensaje = delete_album(album_id)
    print(mensaje)

def menu_albums():
    while True:
        print("\n--- MENÚ ÁLBUMES ---")
        print("1. Listar álbumes")
        print("2. Buscar álbum por ID")
        print("3. Crear álbum")
        print("4. Actualizar álbum")
        print("5. Eliminar álbum")
        print("0. Volver")

        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            mostrar_albums()
        elif opcion == "2":
            mostrar_album_por_id()
        elif opcion == "3":
            crear_album()
        elif opcion == "4":
            actualizar_album()
        elif opcion == "5":
            eliminar_album()
        elif opcion == "0":
            break
        else:
            print("Opción no válida.")
        
