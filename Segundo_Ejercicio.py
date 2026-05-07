def knapsack_fraccionado(articulos, W):
    """
    articulos: lista de tuplas (nombre, precio_total, peso_disponible)
    W: capacidad máxima de la bolsa
    """
    # Calcular ratio valor/peso y ordenar descendentemente
    articulos_con_ratio = []
    for nombre, precio, peso in articulos:
        ratio = precio / peso
        articulos_con_ratio.append((nombre, precio, peso, ratio))
    
    articulos_con_ratio.sort(key=lambda x: x[3], reverse=True)
    
    peso_restante = W
    ganancia_total = 0.0
    solucion = []

    for nombre, precio, peso, ratio in articulos_con_ratio:
        if peso_restante == 0:
            break
        
        # Chequeo de factibilidad
        cantidad_tomar = min(peso, peso_restante)
        
        # Chequeo de solución
        ganancia = cantidad_tomar * ratio
        ganancia_total += ganancia
        peso_restante -= cantidad_tomar
        solucion.append((nombre, cantidad_tomar, ganancia))

    return solucion, ganancia_total


def imprimir_resultado(articulos, W):
    print(f"\n{'='*50}")
    print(f"Capacidad de la bolsa: {W} unidades")
    print(f"{'Artículo':<12}{'Precio':>10}{'Peso':>8}{'Ratio':>10}")
    print("-" * 40)
    for nombre, precio, peso in articulos:
        print(f"{nombre:<12}{precio:>10}{'$'}{peso:>7}{'u':>2}"
              f"{precio/peso:>9.2f}{'$/u'}")
    
    solucion, ganancia = knapsack_fraccionado(articulos, W)
    
    print(f"\nSolución óptima:")
    print(f"{'Artículo':<12}{'Cantidad':>10}{'Ganancia':>12}")
    print("-" * 36)
    for nombre, cantidad, gan in solucion:
        print(f"{nombre:<12}{cantidad:>9}{'u':>2}{'$':>5}{gan:>7.2f}")
    
    print(f"\nGanancia total: ${ganancia:.2f}")
    print(f"Peso utilizado: {W - 0} unidades")


# ─── Caso 1: ejemplo del examen ───────────────────────────
articulos1 = [
    ("Artículo 1", 60,  10),
    ("Artículo 2", 100, 20),
    ("Artículo 3", 120, 30),
]
imprimir_resultado(articulos1, W=50)


# ─── Caso 2: bolsa con capacidad ajustada ─────────────────
articulos2 = [
    ("Oro",    500, 5),
    ("Plata",  300, 10),
    ("Bronce", 100, 20),
]
imprimir_resultado(articulos2, W=15)


# ─── Caso 3: tomar fracciones de varios artículos ─────────
articulos3 = [
    ("Item A", 280, 40),
    ("Item B", 100, 10),
    ("Item C", 120, 20),
    ("Item D",  60, 15),
]
imprimir_resultado(articulos3, W=35)