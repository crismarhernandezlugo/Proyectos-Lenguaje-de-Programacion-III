import datetime

def validar_entero(mensaje, minimo=None, maximo=None, opcional=False):
    """Solicita y valida un número entero."""
    while True:
        valor_str = input(mensaje).strip()
        if opcional and not valor_str:
            return None
        try:
            valor = int(valor_str)
            if (minimo is not None and valor < minimo) or (maximo is not None and valor > maximo):
                print(f"Error: El valor debe estar entre {minimo} y {maximo}.")
                continue
            return valor
        except ValueError:
            print("Error: Debe ingresar un número entero válido.")

def validar_flotante(mensaje, minimo=None, opcional=False):
    """Solicita y valida un número decimal."""
    while True:
        valor_str = input(mensaje).strip()
        if opcional and not valor_str:
            return None
        try:
            valor = float(valor_str)
            if minimo is not None and valor < minimo:
                print(f"Error: El valor mínimo permitido es {minimo}.")
                continue
            return valor
        except ValueError:
            print("Error: Debe ingresar un número decimal válido.")

def validar_texto(mensaje, obligatorio=True):
    """Solicita y valida una cadena de texto."""
    while True:
        valor = input(mensaje).strip()
        if obligatorio and not valor:
            print("Error: Este campo es obligatorio.")
            continue
        return valor

def validar_fecha(mensaje, opcional=False):
    """Solicita y valida una fecha en formato AAAA-MM-DD."""
    while True:
        valor = input(mensaje).strip()
        if opcional and not valor:
            return None
        try:
            datetime.datetime.strptime(valor, "%Y-%m-%d")
            return valor
        except ValueError:
            print("Error: El formato de fecha debe ser AAAA-MM-DD.")

def validar_opcion(mensaje, opciones, opcional=False):
    """Valida que la entrada esté dentro de una lista de opciones permitidas."""
    while True:
        valor = input(mensaje).strip().lower()
        if opcional and not valor:
            return None
        if valor in opciones:
            return valor
        print(f"Error: Opción inválida. Opciones permitidas: {', '.join(opciones)}")
