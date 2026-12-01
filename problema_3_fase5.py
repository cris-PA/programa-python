
# Problema 3: Control de inventario
# Fundamentos de Programacion
# Codigo fuente: autoria propia

inventario = [
    ["A001", "Arroz", 10, 20],
    ["A002", "Aceite", 15, 10],
    ["A003", "Azucar", 5, 15],
    ["A004", "Cafe", 8, 12],
    ["A005", "Leche", 25, 20]
]

def calcular_reabastecimiento(stock_actual, stock_minimo):
    """
      Calcula la cantidad de reabastecimiento necesaria para un artículo.
    """
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad
# titulo del programa
print("::::::SISTEMA DE CONTROL DE INVENTARIO:::::::")

# Recorre la matriz y calcular el reabastecimiento

print("INFORME DE REABASTECIMIENTO")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Llama a la funcion de calculo
    cantidad_pedir = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    # Muestra resultados
    print("\nCodigo:", codigo)
    print("Articulo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a solicitar:", cantidad_pedir)
    if cantidad_pedir > 0:
        print("Estado: Necesita reabastecimiento")
    else:
        print("Estado: Stock suficiente")
print("\n----FIN DEL INFORME DE INVENTARIO----")

