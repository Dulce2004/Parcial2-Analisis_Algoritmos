def hacer_sencillo(monto_centavos):
    denominaciones = [25, 10, 5, 1]
    resultado = {}
    restante = monto_centavos

    for d in denominaciones:
        cantidad = restante // d
        if cantidad > 0:
            resultado[d] = cantidad
            restante -= d * cantidad
        if restante == 0:
            break

    return resultado


def imprimir_resultado(monto_centavos):
    print(f"\nMonto: Q{monto_centavos / 100:.2f} ({monto_centavos} centavos)")
    monedas = hacer_sencillo(monto_centavos)
    total = 0
    for denom, cant in monedas.items():
        print(f"  {cant} moneda(s) de Q{denom / 100:.2f}")
        total += cant
    print(f"  Total de monedas: {total}")


# Casos de prueba
imprimir_resultado(293)   # Q2.93 → Ejemplo del examen
imprimir_resultado(100)   # Q1.00
imprimir_resultado(41)    # Q0.41
imprimir_resultado(367)     # Q3.67 (caso mínimo)
imprimir_resultado(36)    # Q0.36