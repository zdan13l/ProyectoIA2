"""
sudokuMain.py

Proyecto Aplicativo 2 - CSP
Introducción a la IA
Pontificia Universidad Javeriana
"""

# Importar funciones de utilidades y análisis.
from utils import imprimirTablero
from analisis import (compararAlgoritmos, reporteIndividual, tablaComparativa, exportarJSON,)

# Tablero del enunciado (0 = celda vacía).
TABLERO = [
    [0, 0, 3, 0, 2, 0, 6, 0, 0],
    [9, 0, 0, 3, 0, 5, 0, 0, 1],
    [0, 0, 1, 8, 0, 6, 4, 0, 0],
    [0, 0, 8, 1, 0, 2, 9, 0, 0],
    [7, 0, 0, 0, 0, 0, 0, 0, 8],
    [0, 0, 6, 7, 0, 8, 2, 0, 0],
    [0, 0, 2, 6, 0, 9, 5, 0, 0],
    [8, 0, 0, 2, 0, 3, 0, 0, 9],
    [0, 0, 5, 0, 1, 0, 3, 0, 0],
]

# Punto de entrada del programa.
def main() -> None:
    # Imprimir el tablero inicial.
    print("\n" + "═"*54)
    print("  PROYECTO APLICATIVO 2 — SUDOKU CSP")
    print("  Introducción a la Inteligencia Artificial")
    print("  Pontificia Universidad Javeriana")
    print("═"*54)
    imprimirTablero(TABLERO, "Tablero Inicial")

    # Ejecutar los algoritmos y recopilar resultados.
    print("\nEJECUTANDO LOS TRES ALGORITMOS...")

    resultados = compararAlgoritmos(TABLERO)

    # Imprimir reportes individuales de cada algoritmo.
    for r in resultados.values():
        reporteIndividual(r)

    # Imprimir tabla comparativa.
    tablaComparativa(resultados)

    # Exportar resultados a JSON para visualización.
    exportarJSON(TABLERO, resultados)

if __name__ == "__main__":
    main()
