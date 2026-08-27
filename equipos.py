import json
import os

ARCHIVO_EQUIPOS = os.path.join("data", "equipos.json")


equipos = {}


def cargarEquipos():
    global equipos
    if os.path.exists(ARCHIVO_EQUIPOS):
        with open(ARCHIVO_EQUIPOS, "r", encoding="utf-8") as archivo:
            try:
                equipos = json.load(archivo)
            except json.JSONDecodeError:
                equipos = {}
    else:
        equipos = {}
    return equipos
equipos = cargarEquipos()

def guardarEquipos():
    os.makedirs("data", exist_ok=True)
    with open(ARCHIVO_EQUIPOS, "w", encoding="utf-8") as archivo:
        json.dump(equipos, archivo, indent=4, ensure_ascii=False)

def registroEquipos():
    while True:
        codigo = input("Digite el codigo del equipo a registrar: ").strip()
        if codigo.isdigit():
            break
        print("El codigo ingresado es incorrecto, intente nuevamente.")

    while True:
        tipo = input("Digite el tipo de equipo a registrar: ").strip()
        if tipo.isalpha():
            break
        print("El tipo ingresado es incorrecto, intente nuevamente.")
    
    while True:
        marca = input("Digite la marca del equipo a registrar: ").strip()
        if marca.isalpha():
            break
        print("La marca ingresada es incorrecta, intente nuevamente.")

    while True:
        modelo = input("Digite el modelo del equipo a registrar: ").strip()
        if modelo.isdigit():
            break
        print("El modelo ingresado es incorrecto, intente nuevamente.")

    estado = "Disponible"

    datos = {
        "tipo": tipo,
        "marca": marca,
        "modelo": modelo,
        "estado": estado
    }

    equipos[codigo] = datos

    guardarEquipos()

    print("\nSu equipo se ha registrado con exito!")
    return datos