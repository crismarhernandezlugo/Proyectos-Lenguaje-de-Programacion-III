def mostrar_balance_general(datos):
    """Calcula y muestra el balance total."""
    if not datos:
        print("\nNo hay datos para calcular el balance.")
        return

    ingresos = sum(d['monto'] for d in datos if d['tipo'].lower() == 'ingreso')
    gastos = sum(d['monto'] for d in datos if d['tipo'].lower() == 'gasto')
    balance = ingresos - gastos

    print("\n--- Balance General ---")
    print(f"Total Ingresos: {ingresos:,.2f}")
    print(f"Total Gastos:   {gastos:,.2f}")
    print(f"Balance:        {balance:,.2f}")

def mostrar_gastos_por_categoria(datos):
    """Calcula y muestra los gastos agrupados por categoría."""
    if not datos:
        print("\nNo hay datos para generar el reporte.")
        return

    gastos_por_cat = {}
    for d in datos:
        if d['tipo'].lower() == 'gasto':
            cat = d['categoria']
            gastos_por_cat[cat] = gastos_por_cat.get(cat, 0) + d['monto']

    if not gastos_por_cat:
        print("\nNo se registraron gastos.")
        return

    print("\n--- Gastos por Categoría ---")
    print(f"{'Categoría':<20} | {'Monto Total'}")
    print("-" * 35)
    for cat, monto in gastos_por_cat.items():
        print(f"{cat:<20} | {monto:,.2f}")
