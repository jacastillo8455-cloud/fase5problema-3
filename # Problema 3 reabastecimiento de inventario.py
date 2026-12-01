# Problema 3 reabastecimiento de inventario 
#===================================================
# Programa : reabastecimiento de inventario
# Autor: Jarbi Andres Castillo Barrera
# Curso: Fundamentos de programación
# Descripción: calculo de la cantidad exacta a pedir 
# de cada articulo segun el stock actual 
# ==================================================


# programa de reabastecimiento de inventario 
# formato de cada fila : [Codigo, Nombre , Stock actual , Stock minimo requerido]

MATRIZ_INVENTARIO = [
    ["JC01", "access point", 5, 48],
    ["JC02", "router", 30, 25],
    ["JC03", "switch", 40, 25],
    ["JC04", "patch panel de 24 puertos", 15, 25],
    ["JC05", "patch cord", 32, 60],
    ["JC06", "rack de red", 20, 50],

]



def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta a pedir de un articulo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_reabastecimiento(matriz_inventario):
    """Muestra el nombre de cada articulo y la cantidad a solicitar."""
    print("===== CANTIDAD A SOLICITAR POR ARTICULO =====")
    for fila in matriz_inventario:
        try:
            codigo, nombre, stock_actual, stock_minimo = fila
            cantidad = calcular_cantidad_a_pedir(int(stock_actual), int(stock_minimo))
            print(f"{nombre}: {cantidad}")
        except (ValueError, TypeError) as error:
            print(f"Error en la fila {fila}: {error}")



mostrar_reabastecimiento(MATRIZ_INVENTARIO)