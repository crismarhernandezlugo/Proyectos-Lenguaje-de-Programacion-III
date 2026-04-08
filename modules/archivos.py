import json
import os

def cargar_datos(ruta_archivo):
    """Carga los datos desde un archivo JSON."""
    if not os.path.exists(ruta_archivo):
        return []
    try:
        with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
            return json.load(archivo)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def guardar_datos(ruta_archivo, datos):
    """Guarda los datos en un archivo JSON."""
    try:
        with open(ruta_archivo, 'w', encoding='utf-8') as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Error al guardar los datos: {e}")
        return False
