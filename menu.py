print ("")

def menu ():

    print("""---Bienvenido a su portal de prestamos---
    1. Registrar equipos tecnologicos.
    2. Consultar equipos tecnologicos y su disponibilidad.
    3. Registrar estudiantes.
    4. Salir.

    """)

    def mainBase():
        while (True):
            menu()
            opcion = input("Ingrese la opcion que desea realizar: ")
            if opcion.isalpha():
                print("La respuesta es invalida porfavor ingrese un numero")
                mainBase()
            if opcion == "1":
                import equipos
            elif opcion == "2":
                import equipos
                equipos.mostrarEquipos()
            elif opcion == "3":
                import estudiantes
            elif opcion == "4":
                print("Salir")
                break
            print("Gracias por usar este portal de prestamos vuelva pronto.")