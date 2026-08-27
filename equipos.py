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

def generarIdCodigo():
    numero = len(equipos) + 1
    while f"CODIGO {numero:03d}" in equipos:
        numero += 1
    return f"CODIGO {numero:03d}"

def registroEquipos():
    while True:
        tipo = input("Digite el tipo de equipo a registrar: ").strip()
        if tipo.replace("", "").isalpha():
            break
        print("El tipo ingresado es incorrecto, intente nuevamente.")
    
    while True:
        marca = input("Digite la marca del equipo a registrar: ").strip()
        if marca.replace("", "").isalpha():
            break
        print("La marca ingresada es incorrecta, intente nuevamente.")

    while True:
        modelo = input("Digite el modelo del equipo a registrar: ").strip()
        if modelo:
            break
        print("El modelo ingresado es incorrecto, intente nuevamente.")

    estado = "Disponible"
    codigo = generarIdCodigo()
    datos = {
        "tipo": tipo,
        "marca": marca,
        "modelo": modelo,
        "estado": estado
    }

    equipos[codigo] = datos

    guardarEquipos()

    print(f"\nSu equipo se ha registrado con exito! Codigo: {codigo}")
    return datos

def mostrarEquipos():
    if not equipos:
        print("\nNo hay equipos registrados.")
        return
    
    print("\n" + "="*60)
    print(f"{'CODIGO':<12} {'TIPO':<15} {'MARCA':<15} {'MODELO':<15} {'ESTADO':<10}")
    print("="*60)
    
    for codigo, datos in equipos.items():
        print(f"{codigo:<12} {datos['tipo']:<15} {datos['marca']:<15} {datos['modelo']:<15} {datos['estado']:<10}")
    
    print("="*60)
    print(f"Total de equipos: {len(equipos)}")