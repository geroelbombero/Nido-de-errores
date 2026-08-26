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
        codigo = input("Digite el codigo del equipo a registrar: ")
