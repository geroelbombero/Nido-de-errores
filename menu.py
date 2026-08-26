print ""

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
            opcion = input("Ingrese una opcion: ")
            if opcion == "1":
                print("Registrar equipos tecnologicos")
            elif opcion == "2":
                print("Consultar equipos tecnologicos y su disponibilidad")
            elif opcion == "3":
                print("Registrar estudiantes")
            elif opcion == "4":
                print("Salir")
                break
            else:
                print("Opcion invalida. Por favor intente de nuevo.")