from .validaciones import (
    validar_texto,
    validar_flotante,
    validar_fecha,
    validar_opcion,
    validar_entero
)
from .archivos import guardar_datos

def registrar_movimiento(datos, ruta_archivo):
    """Registra un nuevo ingreso o gasto y guarda los cambios."""
    print("\n--- Registro de Movimiento ---")
    id_nuevo = str(len(datos) + 1) if not datos else str(int(max(d['id'] for d in datos)) + 1)
    tipo = validar_opcion("Tipo de movimiento (Ingreso/Gasto): ", ["ingreso", "gasto"])
    descripcion = validar_texto("Descripción: ")
    monto = validar_flotante("Monto: ", minimo=0.01)
    categoria = validar_texto("Categoría: ")
    fecha = validar_fecha("Fecha (AAAA-MM-DD): ")

    nuevo_registro = {
        "id": id_nuevo,
        "tipo": tipo,
        "descripcion": descripcion,
        "monto": monto,
        "categoria": categoria,
        "fecha": fecha
    }
    datos.append(nuevo_registro)
    guardar_datos(ruta_archivo, datos)
    print("\n¡Movimiento registrado con éxito!")

def listar_movimientos(datos):
    """Muestra todos los movimientos registrados."""
    if not datos:
        print("\nNo hay movimientos registrados.")
        return

    print("\n--- Listado de Movimientos ---")
    print(f"{'ID':<5} | {'Tipo':<10} | {'Monto':<10} | {'Categoría':<15} | {'Fecha':<12} | {'Descripción'}")
    print("-" * 80)
    for d in datos:
        print(f"{d['id']:<5} | {d['tipo']:<10} | {d['monto']:<10} | {d['categoria']:<15} | {d['fecha']:<12} | {d['descripcion']}")

def buscar_movimiento(datos):
    """Busca movimientos por categoría o tipo."""
    if not datos:
        print("\nNo hay datos para realizar la búsqueda.")
        return

    opcion = validar_opcion("Buscar por (categoría/tipo): ", ["categoría", "categoria", "tipo"])
    termino = validar_texto(f"Ingrese el/la {opcion} a buscar: ").lower()

    if opcion in ["categoría", "categoria"]:
        clave = "categoria"
    else:
        clave = "tipo"

    resultados = [d for d in datos if termino in d[clave].lower()]

    if not resultados:
        print(f"\nNo se encontraron resultados para: {termino}")
    else:
        listar_movimientos(resultados)

def editar_movimiento(datos, ruta_archivo):
    """Permite editar un movimiento existente y guarda los cambios."""
    if not datos:
        print("\nNo hay movimientos para editar.")
        return

    id_editar = input("\nIngrese el ID del movimiento a editar: ").strip()
    for d in datos:
        if d['id'] == id_editar:
            print("\nDeje en blanco si no desea cambiar el valor.")

            nuevo_tipo = validar_opcion(f"Nuevo tipo ({d['tipo']}): ", ["ingreso", "gasto"], opcional=True)
            if nuevo_tipo:
                d['tipo'] = nuevo_tipo

            nueva_desc = validar_texto(f"Nueva descripción ({d['descripcion']}): ", obligatorio=False)
            if nueva_desc:
                d['descripcion'] = nueva_desc

            nuevo_monto = validar_flotante(f"Nuevo monto ({d['monto']}): ", minimo=0.01, opcional=True)
            if nuevo_monto is not None:
                d['monto'] = nuevo_monto

            nueva_cat = validar_texto(f"Nueva categoría ({d['categoria']}): ", obligatorio=False)
            if nueva_cat:
                d['categoria'] = nueva_cat

            nueva_fecha = validar_fecha(f"Nueva fecha ({d['fecha']}): ", opcional=True)
            if nueva_fecha:
                d['fecha'] = nueva_fecha

            guardar_datos(ruta_archivo, datos)
            print("\n¡Movimiento editado con éxito!")
            return

    print("\nID no encontrado.")

def eliminar_movimiento(datos, ruta_archivo):
    """Elimina un movimiento del sistema y guarda los cambios."""
    if not datos:
        print("\nNo hay movimientos para eliminar.")
        return

    id_eliminar = input("\nIngrese el ID del movimiento a eliminar: ").strip()
    for i, d in enumerate(datos):
        if d['id'] == id_eliminar:
            confirmar = validar_opcion(f"¿Está seguro de eliminar '{d['descripcion']}'? (s/n): ", ["s", "n"])
            if confirmar == 's':
                datos.pop(i)
                guardar_datos(ruta_archivo, datos)
                print("\n¡Movimiento eliminado con éxito!")
            else:
                print("\nOperación cancelada.")
            return

    print("\nID no encontrado.")
