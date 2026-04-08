import os
from modules.archivos import cargar_datos
from modules.menu import mostrar_menu_principal

def main():
    """Función principal para arrancar la aplicación."""
    # Configuración de rutas
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DATA_PATH = os.path.join(BASE_DIR, 'data', 'datos.json')

    # Carga inicial de datos
    datos = cargar_datos(DATA_PATH)

    # Iniciar la interfaz de usuario
    mostrar_menu_principal(datos, DATA_PATH)

if __name__ == "__main__":
    main()
