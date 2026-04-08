from .validaciones import validar_entero
from .operaciones import (
    registrar_movimiento,
    listar_movimientos,
    buscar_movimiento,
    editar_movimiento,
    eliminar_movimiento
)
from .reportes import mostrar_balance_general, mostrar_gastos_por_categoria

def mostrar_menu_principal(datos, ruta_archivo):
    """Muestra el menú principal y gestiona las opciones."""
    while True:
        print("\n" + "="*40)
        print("  SISTEMA DE CONTROL DE GASTOS")
        print("="*40)
        print("1. Registrar movimiento (Ingreso/Gasto)")
        print("2. Listar todos los movimientos")
        print("3. Buscar movimiento (Tipo/Categoría)")
        print("4. Editar movimiento")
        print("5. Eliminar movimiento")
        print("6. Mostrar balance general")
        print("7. Mostrar gastos por categoría")
        print("8. Salir")
        print("="*40)

        opcion = validar_entero("Seleccione una opción: ", 1, 8)

        if opcion == 1:
            registrar_movimiento(datos, ruta_archivo)
        elif opcion == 2:
            listar_movimientos(datos)
        elif opcion == 3:
            buscar_movimiento(datos)
        elif opcion == 4:
            editar_movimiento(datos, ruta_archivo)
        elif opcion == 5:
            eliminar_movimiento(datos, ruta_archivo)
        elif opcion == 6:
            mostrar_balance_general(datos)
        elif opcion == 7:
            mostrar_gastos_por_categoria(datos)
        elif opcion == 8:
            print("\nGracias por usar el sistema. ¡Hasta luego!")
            break
