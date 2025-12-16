ARCHIVO = "registro.txt"

def crear_archivo():
    with open(ARCHIVO, "w") as f:
        pass
    print("Archivo creado correctamente.")

def guardar_registro():
    nombre = input("Nombre: ")
    matricula = input("Matricula: ")
    correo = input("Correo: ")
    telefono = input("Telefono: ")

    with open(ARCHIVO, "a") as f:
        f.write(f"NOMBRE: {nombre}\n")
        f.write(f"MATRICULA: {matricula}\n")
        f.write(f"CORREO: {correo}\n")
        f.write(f"TELEFONO: {telefono}\n\n")

    print("Registro guardado.")

def leer_archivo():
    try:
        with open(ARCHIVO, "r") as f:
            print("\n--- CONTENIDO DEL ARCHIVO ---")
            print(f.read())
    except FileNotFoundError:
        print("El archivo no existe.")

def actualizar_nombre():
    try:
        viejo = input("Nombre a buscar: ")
        nuevo = input("Nuevo nombre: ")

        with open(ARCHIVO, "r") as f:
            contenido = f.read()

        contenido = contenido.replace(f"NOMBRE: {viejo}", f"NOMBRE: {nuevo}")

        with open(ARCHIVO, "w") as f:
            f.write(contenido)

        print("Nombre actualizado.")

    except FileNotFoundError:
        print("El archivo no existe.")

def menu():
    while True:
        print("\n--- MENU ---")
        print("1. Crear archivo")
        print("2. Guardar registros")
        print("3. Leer archivo")
        print("4. Actualizar nombre")
        print("5. Cerrar")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            crear_archivo()
        elif opcion == "2":
            guardar_registro()
        elif opcion == "3":
            leer_archivo()
        elif opcion == "4":
            actualizar_nombre()
        elif opcion == "5":
            print("Programa cerrado.")
            break
        else:
            print("Opcion invalida.")

menu()
