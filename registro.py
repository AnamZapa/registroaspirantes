registro_aspirantes = []

def registrar_aspirante():
    documento = input("Ingrese el número de documento: ")

    # Validar documento repetido
    for aspirante in registro_aspirantes:
        if aspirante["documento"] == documento:
            print("Ya existe un aspirante con ese documento.")
        return

    nombre = input("Ingrese su nombre completo: ")
    carrera = input("Ingrese la carrera a la que aspira: ")

    nuevo_aspirante = {
        "documento": documento,
        "nombre": nombre,
        "carrera": carrera,
        "estado": "pendiente"
    }

    registro_aspirantes.append(nuevo_aspirante)
    print("Aspirante registrado exitosamente.")

def mostrar_aspirantes():
    if not registro_aspirantes:
        print("No hay aspirantes registrados.")
    else:
        print("\nLista de Aspirantes:")
        for aspirante in registro_aspirantes:
            print(f"""
            Documento: {aspirante['documento']}
            Nombre: {aspirante['nombre']}
            Carrera: {aspirante['carrera']}
            Estado: {aspirante['estado']}
            """)

def menu():
    while True:
        print("\n Registro de Aspirantes")
        print("1. Registrar Aspirante")
        print("2. Mostrar Aspirantes")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_aspirante()
        elif opcion == "2":
            mostrar_aspirantes()
        elif opcion == "3":
            print("Saliendo del programa.")
            break
        else:
            print("Opción no válida.")

menu()
