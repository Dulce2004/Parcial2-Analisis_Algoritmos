def nokia_combinations(n):
    """
    Cuenta combinaciones de n dígitos en teclado Nokia 3230.
    Cada siguiente dígito debe ser adyacente (arriba/abajo/izq/der)
    al anterior. * y # están prohibidos.
    
    Teclado:  1 2 3
              4 5 6
              7 8 9
              * 0 #
    """
    # Vecinos de cada dígito (incluyendo sí mismo)
    # CORRECCIÓN: 8 ahora incluye al 5 (adyacencia bidireccional con 5↔8)
    vecinos = {
        0: [0, 8],
        1: [1, 2, 4],
        2: [1, 2, 3, 5],
        3: [2, 3, 6],
        4: [1, 4, 5, 7],
        5: [2, 4, 5, 6, 8],
        6: [3, 5, 6, 9],
        7: [4, 7, 8],
        8: [0, 5, 7, 8, 9],  # ← CORRECCIÓN: se agrega el 5
        9: [6, 8, 9],
    }

    digitos_validos = list(vecinos.keys())

    # Caso base: n = 1
    dp = {d: 1 for d in digitos_validos}

    # Construcción bottom-up
    for k in range(2, n + 1):
        dp_nuevo = {d: 0 for d in digitos_validos}
        for d in digitos_validos:
            for v in vecinos[d]:
                dp_nuevo[d] += dp[v]
        dp = dp_nuevo

    total = sum(dp.values())
    return total, dp


def listar_combinaciones(n):
    """Genera explícitamente todas las combinaciones (solo para n pequeño)."""
    vecinos = {
        0: [0, 8],
        1: [1, 2, 4],
        2: [1, 2, 3, 5],
        3: [2, 3, 6],
        4: [1, 4, 5, 7],
        5: [2, 4, 5, 6, 8],
        6: [3, 5, 6, 9],
        7: [4, 7, 8],
        8: [0, 5, 7, 8, 9],  # ← CORRECCIÓN
        9: [6, 8, 9],
    }

    if n == 1:
        return [str(d) for d in range(10)]

    combinaciones = []

    def backtrack(secuencia):
        if len(secuencia) == n:
            combinaciones.append(''.join(map(str, secuencia)))
            return
        ultimo = secuencia[-1]
        for v in vecinos[ultimo]:
            secuencia.append(v)
            backtrack(secuencia)
            secuencia.pop()

    for inicio in range(10):
        backtrack([inicio])

    return sorted(combinaciones)


def imprimir_resultado(n):
    total, dp = nokia_combinations(n)

    print(f"\n{'='*50}")
    print(f"n = {n} dígitos")
    print(f"\nTeclado Nokia 3230:")
    print("  [ 1 ][ 2 ][ 3 ]")
    print("  [ 4 ][ 5 ][ 6 ]")
    print("  [ 7 ][ 8 ][ 9 ]")
    print("  [ * ][ 0 ][ # ]")
    print(f"\nCombinaciones por dígito final:")
    print(f"  {'Dígito':<10}{'Combinaciones':>15}")
    print(f"  {'-'*25}")

    teclado_orden = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
    for d in teclado_orden:
        print(f"  {d:<10}{dp[d]:>15}")

    print(f"\n  Total de combinaciones: {total}")


# ─── Casos de prueba ──────────────────────────────────────
imprimir_resultado(1)
imprimir_resultado(2)
imprimir_resultado(3)
imprimir_resultado(5)
imprimir_resultado(10)

# ─── Verificación explícita para n=2 ──────────────────────
print(f"\n{'='*50}")
print(f"Listado explícito para n=2:")
combis = listar_combinaciones(2)
print(f"  {combis}")
print(f"  Total: {len(combis)}")