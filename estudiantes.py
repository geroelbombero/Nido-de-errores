import json
import os

ARCHIVO_ESTUDIANTES = os.path.join("data", "estudiantes.json")

estudiantes = {}

def cargarEstudiantes():
    global estudiantes
    if os.path.exists(ARCHIVO_ESTUDIANTES):
        with open(ARCHIVO_ESTUDIANTES, "r", encoding="utf-8") as archivo:
            try:
                estudiantes = json.load(archivo)
            except json.JSONDecodeError:
                estudiantes = {}
    else:
        estudiantes = {}
    return estudiantes

estudiantes = cargarEstudiantes()

def guardarEstudiantes():
    os.makedirs("data", exist_ok=True)
    with open(ARCHIVO_ESTUDIANTES, "w", encoding="utf-8") as archivo:
        json.dump(estudiantes, archivo, indent=4, ensure_ascii=False)

def registroEstudiantes():
    while True:
        nombre = input("Ingrese el nombre: ").strip()
        if nombre and nombre.replace(" ", "").isalpha():
            break
        print("ERROR: Nombre inválido. Debe contener solo letras y espacios, y no estar vacío.")

    while True:
        try:
            cedula = int(input("Ingrese la cédula: "))
            if 100000 <= cedula <= 9999999999:
                break
            print("ERROR: Cédula inválida. Debe tener entre 6 y 10 dígitos.")
        except ValueError:
            print("ERROR: Debe ingresar un número entero.")

    while True:
        try:
            edad = int(input("Ingrese su edad: "))
            if 15 <= edad <= 90:
                break
            print("ERROR: edad inválida. Debe tener entre 15 y 90 años.")
        except ValueError:
            print("ERROR: Debe ingresar un número entero.")

    while True:
        correo = input("Ingrese el correo electrónico: ").strip()
        if "@" in correo and "." in correo:
            break
        print("ERROR: Correo inválido. Debe contener @ y .")

    while True:
        carrera = input("Ingrese la carrera: ").strip()
        if carrera and carrera.replace(" ", "").isalpha():
            break
        print("ERROR: Carrera inválida. Debe contener solo letras y espacios, y no estar vacío.")

    datos = {
        "nombre": nombre,
        "cedula": cedula,
        "edad": edad,
        "correo": correo,
        "carrera": carrera
    }

    estudiantes[str(cedula)] = datos

    guardarEstudiantes()

    print(f"\nSu estudiante se ha registrado con exito! Cedula: {cedula}")
    return datos

