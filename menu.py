print("")

def menu():
    print("""---Bienvenido a su portal de prestamos---
    1. Registrar equipos tecnologicos.
    2. Consultar equipos tecnologicos y su disponibilidad.
    3. Registrar estudiantes.
    4. Salir.

    """)

def mainBase():
    while True:
        menu()
        opcion = input("Ingrese la opcion que desea realizar: ")

        if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 4:
            print("La respuesta es invalida, por favor ingrese un numero del 1 al 4")
            continue

        opcion = int(opcion)

        if opcion == 1:
            import equipos
            equipos.registroEquipos()
        elif opcion == 2:
            import equipos
            equipos.mostrarEquipos()
        elif opcion == 3:
            import estudiantes
            estudiantes.pedir_nombre()
            estudiantes.pedir_cedula()
            estudiantes.pedir_entero()
            estudiantes.pedir_correo()
            estudiantes.pedir_carrera()
        elif opcion == 4:
            print("Salir")
            break

    print("Gracias por usar este portal de prestamos vuelva pronto.")

if __name__ == "__main__":
    mainBase()