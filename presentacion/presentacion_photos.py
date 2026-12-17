from prettytable import PrettyTable
from negocio.negocio_photos import (
    listar_photos,
    buscar_photos_por_id,
    crear_photo,
    actualizar_photo,
    eliminar_photo
)

def recortar(texto: str, limite: int = 40) -> str:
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


def pedir_texto_obligatorio(mensaje: str) -> str | None:
    texto = input(mensaje).strip()
    if not texto:
        print("Este campo no puede estar vacio.")
        return None
    return texto

""""" //// FUNCIONES CRUD //// """""

def listar_photos_ui():
    ok, resultado = listar_photos()
    if not ok:
        print(resultado)
        return
    
    tabla = PrettyTable()
    tabla.field_names = {"ID", "Album ID", "Titulo", "URL"}
    for item in resultado:
        tabla.add_row([
            item.get("id"),
            item.get("albumId"),
            recortar(item.get("title", ""), 35),
            recortar(item.get("url", ""), 40),
            
        ])
        print(tabla)
        
def buscar_photo_ui():
    photo_id = pedir_entero("Ingrese el ID de la foto: ")
    if photo_id is None:
        return
    
    ok, resultado = buscar_photos_por_id(photo_id)
    if not ok:
        print(resultado)
        return
    
    if not isinstance(resultado, dict) or not resultado:
        print("No se encontro una foto con esa ID. ")
        return
    
    tabla = PrettyTable()
    tabla.field_names = {"ID", "Album ID", "Titulo", "URL", "Thumbnail"}
    tabla.add_row([
        resultado.get("id"),
        resultado.get("albumId"),
        recortar(resultado.get("title", ""), 35),
        recortar(resultado.get("url", ""), 35),
        recortar(resultado.get("thumbnailUrl", ""), 35),
        
    ])
    print(tabla)
    
def crear_photo_ui():
    album_id = pedir_entero("Ingrese el ID del album: ")
    if album_id is None:
        return
    
    title = pedir_texto_obligatorio("Ingrese el titulo de la foto: ")
    if title is None: 
        return
    
    url = pedir_texto_obligatorio("Ingresa la URL de la foto: ")
    if url is None:
        return
    
    thumbnail = input("Ingrese la URL del thumbnail (opcional, Enter para usar la misma URL) ").strip()
    
    ok, resultado = crear_photo(album_id, title, url, thumbnail or None)
    if not ok:
        print(resultado)
        return
    
    print(f"Foto creada con exito (ID asignado: {resultado.get('id')}). ")
    
def actualizar_photo_ui():
    photo_id = pedir_entero("Ingrese el ID de la foto a actualizar: ")
    if photo_id is None:
        return
    
    album_id = pedir_entero("Ingrese el nuevo ID del album: ")
    if album_id is None:
        return
    
    title = pedir_texto_obligatorio("Ingrese el nuevo titulo: ")
    if title is None:
        return
    
    url = pedir_texto_obligatorio("Ingrese la nueva URL de la foto: ")
    if url is None:
        return
    
    thumbnail = input("Ingrese la nueva URL del thumbnail (opcional, Enter para usar la misma URL): ").strip()
    
    ok, resultado = actualizar_photo(photo_id, album_id, title, url, thumbnail or None)
    if not ok:
        print(resultado)
        return
    
    print(f"Foto actualizada con exito (ID. {resultado.get('id')}). ")
    
def eliminar_photo_ui():
    photo_id = pedir_entero("Ingrese el ID de la foto a eliminar: ")
    if photo_id is None:
        return
    
    ok, resultado = eliminar_photo(photo_id)
    if not ok:
        print(resultado)
        return 
    
    print(resultado)
    
def menu_photos():
    while True:
        print("\n--- MENU PHOTOS ---")
        print("1. Listar fotos")
        print("2. Buscar foto por ID")
        print("3. Crear foto")
        print("4. Actualizar foto")
        print("5. Eliminar foto")
        print("0. Volver")

        opcion = input("Selecciona una opcion: ").strip()
        if opcion == "1":
            listar_photos_ui()
        elif opcion == "2":
            buscar_photo_ui()
        elif opcion == "3":
            crear_photo_ui()
        elif opcion == "4":
            actualizar_photo_ui()
        elif opcion == "5":
            eliminar_photo_ui()
        elif opcion == "0":
            break
        else:
            print("Opcion no valida.")

    
        
