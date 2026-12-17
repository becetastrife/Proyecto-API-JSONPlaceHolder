"""Menús para seleccionar grupos de datos y operaciones de JSONPlaceholder."""

from auxiliares import grupos
from presentacion.presentacion_posts import (
    obtener_posts,
    obtener_post_por_id,
    crear_post,
    actualizar_post,
    eliminar_post
)
from presentacion.presentacion_album import (
    mostrar_albums,
    mostrar_album_por_id,
    crear_album,
    actualizar_album,
    eliminar_album,
)

from presentacion.presentacion_comments import menu_comments

from presentacion.presentacion_todos import menu_todos

from presentacion.presentacion_photos import menu_photos

from presentacion.presentacion_users import menu_users

""" /// MENU DE LOS CODIGOS /// """

def menu_posts():
    """Solicita y ejecuta una operación GET o CRUD para el grupo posts."""
    acciones = {
        "1": ("GET (todas)", obtener_posts),
        "2": ("GET por ID", obtener_post_por_id),
        "3": ("POST", crear_post),
        "4": ("PUT", actualizar_post),
        "5": ("DELETE", eliminar_post),
    }

    while True:
        print("\n=== Operaciones de posts ===")
        for opcion, (metodo, _) in acciones.items():
            print(f"{opcion}. {metodo}")
        print("6. Volver al menú principal")

        seleccion = input("Seleccione una operación [1-6]: ").strip()
        if seleccion == "6":
            return
        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print("Opción no válida. Intente nuevamente.")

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
        

def menu_principal():
    """Solicita y devuelve un grupo de datos de JSONPlaceholder."""
    while True:
        print("\n=== Menú principal ===")
        for opcion, grupo in grupos.items():
            print(f"{opcion}. {grupo}")

        seleccion = input("Seleccione el grupo de datos [1-6]: ").strip()
        if seleccion in grupos:
            grupo = grupos[seleccion]
            print(f"Grupo seleccionado: {grupo}")
            if grupo == "posts":
                menu_posts()
                continue
            elif grupo == "albums":
                menu_albums()
                continue
            elif grupo == "comments":
                menu_comments()
                continue
            elif grupo == "todos":
                menu_todos()
                continue
            elif grupo == "photos":
                menu_photos()
                continue
            elif grupo == "users":
                menu_users()
                continue
            else:
                print(
                    f"Las operaciones para '{grupo}' deben ser implementadas "
                    "por los estudiantes."
                )
            return grupo

        print("Opción no válida. Intente nuevamente.")

        