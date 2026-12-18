from prettytable import PrettyTable
from negocio.negocio_users import (
    listar_user,
    buscar_user_por_id,
    crear_user,
    actualizar_user,
    eliminar_user,
    
)

def recortar(texto: str, limite: int = 35) -> str:
    limpio = str(texto or "").replace("\n", " ").strip()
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


def extraer_ciudad(usuario: dict) -> str:
    address = usuario.get("address")
    if isinstance(address, dict):
        return str(address.get("city", ""))
    return ""


def extraer_empresa(usuario: dict) -> str:
    company = usuario.get("company")
    if isinstance(company, dict):
        return str(company.get("name", ""))
    return ""


""""" //// FUNCIONES CRUD //// """""

def listar_users_ui():
    ok, resultado = listar_user()
    if not ok:
        print(resultado)
        return
    
    tabla = PrettyTable()
    tabla.field_names = ["ID", "Nombre", "Usuario", "Email", "Ciudad", "Empresa"]
    for item in resultado:
        if isinstance(item, dict):
            tabla.add_row([
                item.get("id"),
                recortar(item.get("name", ""), 25),
                recortar(item.get("username", ""), 18),
                recortar(item.get("email", ""), 28),
                recortar(extraer_ciudad(item), 18),
                recortar(extraer_empresa(item), 22),
                
            ])
    print(tabla)

def buscar_user_ui():
    user_id = pedir_entero("Ingrese el ID del usuario: ")
    if user_id is None:
        return
    
    ok, resultado = buscar_user_por_id(user_id)
    if not ok:
        print(resultado)
        return
    
    if not isinstance(resultado, dict) or not resultado:
        print("No se encontro un usuario con ese ID. ")   
        return
    
    address = resultado.get("address") if isinstance(resultado.get("address"), dict) else {}
    company = resultado.get("company") if isinstance(resultado.get("company"), dict) else {}

    tabla = PrettyTable()
    tabla.field_names = ["Campo", "Valor"]
    tabla.add_row(["ID", resultado.get("id")])
    tabla.add_row(["Nombre", recortar(resultado.get("name", ""), 45)])
    tabla.add_row(["Usuario", recortar(resultado.get("username", ""), 45)])
    tabla.add_row(["Email", recortar(resultado.get("email", ""), 45)])
    tabla.add_row(["Telefono", recortar(resultado.get("phone", ""), 45)])
    tabla.add_row(["Sitio web", recortar(resultado.get("website", ""), 45)])
    tabla.add_row(["Direccion", recortar(f"{address.get('street', '')}, {address.get('city', '')}".strip(", "), 45)])
    tabla.add_row(["Empresa", recortar(company.get("name", ""), 45)])
    print(tabla)
    

def crear_user_ui():
    name = pedir_texto_obligatorio("Ingrese el nombre completo: ")
    if name is None:
        return
    
    username = pedir_texto_obligatorio("Ingrese el nombre de usuario: ")
    if username is None:
        return
    
    email = pedir_texto_obligatorio("Ingrese un correo electronico: ")
    if email is None:
        return
    
    phone = input("Ingrese el telefono (opcional): ").strip()
    website = input("ingrese el sitio web (opcional): ").strip()
    street = input("Ingrese la calle (opcional): ").strip()
    city = input("Ingrese la ciudad (opcional): ").strip()
    company_name = input("Ingrese el nombre de la empresa (opcional): ").strip()
    
    ok, resultado = crear_user(
        name=name,
        username=username,
        email=email,
        phone=phone,
        website=website,
        street=street,
        city=city,
        company_name=company_name,
        
    )
    if not ok:
        print(resultado)
        return
    
    print(f"Usuario creado con exito (ID asignado: {resultado.get('id')}).")
    
def actualizar_user_ui():
    user_id = pedir_entero("Ingrese el ID del usuario a actualizar: ")
    if user_id is None:
        return
    
    name = pedir_texto_obligatorio("Ingrese el nuevo nombre completo: ")
    if name is None:
        return
    
    username = pedir_texto_obligatorio("Ingrese el nuevo nombre de usuario: ")
    if username is None:
        return
    
    email = pedir_texto_obligatorio("Ingrese el nuevo correo electronico: ")
    if email is None:
        return
    
    phone = input("Ingrese el telefono (opcional): ").strip()
    website = input("ingrese el sitio web (opcional): ").strip()
    street = input("Ingrese la calle (opcional): ").strip()
    city = input("Ingrese la ciudad (opcional): ").strip()
    company_name = input("Ingrese el nombre de la empresa (opcional): ").strip()
    
    ok, resultado = actualizar_user(
            user_id=user_id,
            name=name,
            username=username,
            email=email,
            phone=phone,
            website=website,
            street=street,
            city=city,
            company_name=company_name,
    )
    if not ok:
        print(resultado)
        return
    
    print(f"Usuario actualizado con exito (ID: {resultado.get('id')}). ")
    
def eliminar_user_ui():
    user_id = pedir_entero("Ingrese el ID del usuario a eliminar: ")
    if user_id is None:
        return
    
    ok, resultado = eliminar_user(user_id)
    if not ok:
        print(resultado)
        return 
    
    print(resultado)

def menu_users():
    while True:
        print("\n--- MENU USERS ---")
        print("1. Listar usuarios")
        print("2. Buscar usuario por ID")
        print("3. Crear usuario")
        print("4. Actualizar usuario")
        print("5. Eliminar usuario")
        print("0. Volver")

        opcion = input("Selecciona una opcion: ").strip()
        if opcion == "1":
            listar_users_ui()
        elif opcion == "2":
            buscar_user_ui()
        elif opcion == "3":
            crear_user_ui()
        elif opcion == "4":
            actualizar_user_ui()
        elif opcion == "5":
            eliminar_user_ui()
        elif opcion == "0":
            break
        else:
            print("Opcion no valida.")
    