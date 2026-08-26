import json
import os

def cargar_datos(archivo):
    if not os.path.exists(archivo):
        return {}
    try:
        with open(archivo, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}
def guardar_datos(archivo, datos):
    carpeta = os.path.dirname(archivo)
    if carpeta and not os.path.exists(carpeta):
        os.makedirs(carpeta, exist_ok=True)
    with open(archivo, 'w') as f:
        json.dump(datos, f, indent=4)



def pedir_nombre(mensaje):
    while True:
        nombre = input(mensaje).strip()
        if nombre and nombre.replace(" ", "").isalpha():
            return nombre
        print("\nERROR: Nombre inválido. Debe contener solo letras y espacios, y no estar vacío.\n")


def pedir_cedula(mensaje):
    while True:
        cedula = pedir_entero(mensaje)
        if 100000 <= cedula <= 9999999999:
            return cedula
        print("\nERROR: Cédula inválida. Debe tener entre 6 y 10 dígitos.\n")


def pedir_entero(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
            return valor
        except ValueError:
            print("\nERROR: Debe ingresar un número entero.\n")

def pedir_correo(mensaje):
    while True:
        correo = input(mensaje).strip()
        if "@" in correo and "." in correo:
            return correo
        print("\nERROR: Correo inválido. Debe contener @ y .\n")

def pedir_carrera(mensaje):
    while True:
        carrera = input(mensaje).strip()
        if carrera and carrera.replace(" ", "").isalpha():
            return carrera
        print("\nERROR: Carrera inválida. Debe contener solo letras y espacios, y no estar vacío.\n")