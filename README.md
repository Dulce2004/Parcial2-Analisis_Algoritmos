# Parcial 2 — Análisis de Algoritmos

Repositorio con las soluciones del segundo parcial del curso de Análisis de Algoritmos (UVG, 7° semestre).

---

## Ejercicio 1 — Dar Sencillo (Greedy)

**Archivo:** `Primer_Ejercicio.py`

Implementación de un algoritmo **greedy** para calcular el cambio mínimo en monedas guatemaltecas dado un monto en centavos.

**Denominaciones utilizadas:** Q0.25, Q0.10, Q0.05, Q0.01

El algoritmo selecciona en cada paso la moneda de mayor valor que no supere el monto restante, garantizando el número mínimo de monedas para el sistema monetario guatemalteco.

**Casos de prueba:**
- Q2.93, Q1.00, Q0.41, Q3.67, Q0.36

---

## Ejercicio 2 — Mochila Fraccionada (Fractional Knapsack)

**Archivo:** `Segundo_Ejercicio.py`

Implementación del problema de la **mochila fraccionada** usando un algoritmo greedy.

**Estrategia:** Se calcula el ratio valor/peso de cada artículo, se ordenan de mayor a menor, y se toman porciones de cada artículo según la capacidad disponible de la bolsa.

**Casos de prueba:**
1. 3 artículos clásicos con capacidad W=50 (ejemplo del examen)
2. Oro, Plata y Bronce con capacidad W=15
3. 4 artículos donde se deben tomar fracciones, con capacidad W=35

---

## Ejercicio 3 — Combinaciones Teclado Nokia 3230 (Programación Dinámica)

**Archivo:** `Tercer_Ejercicio.py`

Cuenta el número de secuencias válidas de `n` dígitos en el teclado de un **Nokia 3230**, donde cada dígito siguiente debe ser adyacente (arriba/abajo/izquierda/derecha) al anterior. Las teclas `*` y `#` están prohibidas.

```
[ 1 ][ 2 ][ 3 ]
[ 4 ][ 5 ][ 6 ]
[ 7 ][ 8 ][ 9 ]
[ * ][ 0 ][ # ]
```

**Enfoque:** Programación dinámica bottom-up. El estado `dp[d]` representa cuántas secuencias de longitud `k` terminan en el dígito `d`.

**Casos de prueba:** n = 1, 2, 3, 5, 10 (con verificación explícita para n=2)
