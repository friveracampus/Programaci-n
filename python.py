#Variables

articulos = []
id_actual = 1

#Funciones

#Funcion crear articulo
def crear_articulo():
    global id_actual
    nombre = input("Nombre del artículo: ")
    precio = float(input("Precio: "))
    stock = int(input("Stock: "))
    articulo = {"id": id_actual, "nombre": nombre, "precio": precio, "stock": stock, "activo": True}
    articulos.append(articulo)
    id_actual = id_actual + 1
    print("Artículo creado.\n")

#Funcion listar articulo
def listar_articulos():
    if len(articulos) == 0:
        print("No hay artículos.\n")
    else:
        for a in articulos:
            estado = "Activo" if a["activo"] else "Inactivo"
            print(a["id"], a["nombre"], a["precio"], a["stock"], estado)
        print()

#Funcion buscar articulo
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

#Funcion actualizar articulo
def actualizar_articulo():
    id_buscar = int(input("ID a actualizar: "))
    for a in articulos:
        if a["id"] == id_buscar:
            a["nombre"] = input("Nuevo nombre: ")
            a["precio"] = float(input("Nuevo precio: "))
            a["stock"] = int(input("Nuevo stock: "))
            print("Actualizado.\n")
            return
    print("No encontrado.\n")

#Funcion eliminar articulo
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
            i = i + 1
    if eliminado:
        print("Eliminado.\n")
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

# Funcion logica del programa

def menu():
    salir = False
    while not salir:
        print("=== MENÚ ===")
        print("1. Crear artículo")
        print("2. Listar artículos")
        print("3. Buscar artículo")
        print("4. Actualizar artículo")
        print("5. Eliminar artículo")
        print("6. Activar/Inactivar")
        print("7. Salir")

        op = input("Elige una opción: ")

        if op == "1":
            crear_articulo()
        elif op == "2":
            listar_articulos()
        elif op == "3":
            buscar_articulo()
        elif op == "4":
            actualizar_articulo()
        elif op == "5":
            eliminar_articulo()
        elif op == "6":
            alternar_activo()
        elif op == "7":
            print("Adiós.")
            salir = True
        else:
            print("Opción no válida.\n")

menu()