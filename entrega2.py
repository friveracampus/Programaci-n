# ===== MINI TIENDA ONLINE - ENTREGA 2 =====

# Variables
articulos = []
usuarios = []
id_articulo_actual = 1
id_usuario_actual = 1


# ===== FUNCIONES DE ARTÍCULOS =====

def crear_articulo():
    global id_articulo_actual
    nombre = input("Nombre del artículo: ")
    precio = float(input("Precio: "))
    stock = int(input("Stock: "))
    articulo = {"id": id_articulo_actual, "nombre": nombre, "precio": precio, "stock": stock, "activo": True}
    articulos.append(articulo)
    id_articulo_actual += 1
    print("Artículo creado.\n")


def listar_articulos():
    if len(articulos) == 0:
        print("No hay artículos.\n")
    else:
        for a in articulos:
            estado = "Activo" if a["activo"] else "Inactivo"
            print(a["id"], a["nombre"], a["precio"], a["stock"], estado)
        print()


def buscar_articulo():
    id_buscar = int(input("ID a buscar: "))
    encontrado = None
    for a in articulos:
        if a["id"] == id_buscar:
            encontrado = a
    if encontrado == None:
        print("No encontrado.\n")
    else:
        print(encontrado, "\n")


def actualizar_articulo():
    id_buscar = int(input("ID a actualizar: "))
    for a in articulos:
        if a["id"] == id_buscar:
            a["nombre"] = input("Nuevo nombre: ")
            a["precio"] = float(input("Nuevo precio: "))
            a["stock"] = int(input("Nuevo stock: "))
            print("Artículo actualizado.\n")
            return
    print("No encontrado.\n")


def eliminar_articulo():
    id_borrar = int(input("ID a eliminar: "))
    i = 0
    eliminado = False
    while i < len(articulos):
        if articulos[i]["id"] == id_borrar:
            articulos.pop(i)
            eliminado = True
            i = len(articulos)
        else:
            i += 1
    if eliminado:
        print("Artículo eliminado.\n")
    else:
        print("No encontrado.\n")


def alternar_activo():
    id_cambio = int(input("ID a cambiar estado: "))
    for a in articulos:
        if a["id"] == id_cambio:
            a["activo"] = not a["activo"]
            print("Estado cambiado.\n")
            return
    print("No encontrado.\n")


def menu_articulos():
    salir = False
    while not salir:
        print("\n=== MENÚ DE ARTÍCULOS ===")
        print("1. Crear artículo")
        print("2. Listar artículos")
        print("3. Buscar artículo")
        print("4. Actualizar artículo")
        print("5. Eliminar artículo")
        print("6. Activar/Inactivar")
        print("7. Volver")

        op = input("Elige una opción: ")
        if op == "1": crear_articulo()
        elif op == "2": listar_articulos()
        elif op == "3": buscar_articulo()
        elif op == "4": actualizar_articulo()
        elif op == "5": eliminar_articulo()
        elif op == "6": alternar_activo()
        elif op == "7": salir = True
        else: print("Opción no válida.\n")


# ===== FUNCIONES DE USUARIOS =====

def crear_usuario():
    global id_usuario_actual
    nombre = input("Nombre del usuario: ")
    email = input("Email: ")
    while "@" not in email or "." not in email:
        print("Email inválido. Inténtalo otra vez.")
        email = input("Email: ")
    usuario = {"id": id_usuario_actual, "nombre": nombre, "email": email, "activo": True}
    usuarios.append(usuario)
    id_usuario_actual += 1
    print("Usuario creado.\n")


def listar_usuarios():
    if len(usuarios) == 0:
        print("No hay usuarios.\n")
    else:
        for u in usuarios:
            estado = "Activo" if u["activo"] else "Inactivo"
            print(u["id"], u["nombre"], u["email"], estado)
        print()


def buscar_usuario():
    id_buscar = int(input("ID a buscar: "))
    encontrado = None
    for u in usuarios:
        if u["id"] == id_buscar:
            encontrado = u
    if encontrado == None:
        print("No encontrado.\n")
    else:
        print(encontrado, "\n")


def actualizar_usuario():
    id_buscar = int(input("ID a actualizar: "))
    for u in usuarios:
        if u["id"] == id_buscar:
            u["nombre"] = input("Nuevo nombre: ")
            email = input("Nuevo email: ")
            while "@" not in email or "." not in email:
                print("Email inválido. Inténtalo otra vez.")
                email = input("Nuevo email: ")
            u["email"] = email
            print("Usuario actualizado.\n")
            return
    print("No encontrado.\n")


def eliminar_usuario():
    id_borrar = int(input("ID a eliminar: "))
    i = 0
    eliminado = False
    while i < len(usuarios):
        if usuarios[i]["id"] == id_borrar:
            usuarios.pop(i)
            eliminado = True
            i = len(usuarios)
        else:
            i += 1
    if eliminado:
        print("Usuario eliminado.\n")
    else:
        print("No encontrado.\n")


def alternar_activo_usuario():
    id_cambio = int(input("ID a cambiar estado: "))
    for u in usuarios:
        if u["id"] == id_cambio:
            u["activo"] = not u["activo"]
            print("Estado cambiado.\n")
            return
    print("No encontrado.\n")


def menu_usuarios():
    salir = False
    while not salir:
        print("\n=== MENÚ DE USUARIOS ===")
        print("1. Crear usuario")
        print("2. Listar usuarios")
        print("3. Buscar usuario")
        print("4. Actualizar usuario")
        print("5. Eliminar usuario")
        print("6. Activar/Inactivar")
        print("7. Volver")

        op = input("Elige una opción: ")
        if op == "1": crear_usuario()
        elif op == "2": listar_usuarios()
        elif op == "3": buscar_usuario()
        elif op == "4": actualizar_usuario()
        elif op == "5": eliminar_usuario()
        elif op == "6": alternar_activo_usuario()
        elif op == "7": salir = True
        else: print("Opción no válida.\n")


# ===== MENÚ PRINCIPAL =====

def menu_principal():
    salir = False
    while not salir:
        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Gestión de Artículos")
        print("2. Gestión de Usuarios")
        print("3. Salir")

        op = input("Elige una opción: ")
        if op == "1": menu_articulos()
        elif op == "2": menu_usuarios()
        elif op == "3":
            print("Adiós.")
            salir = True
        else: print("Opción no válida.\n")


# ===== INICIO DEL PROGRAMA =====
menu_principal()


