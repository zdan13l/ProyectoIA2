"""
analisis.py

Módulo de análisis: ejecuta los tres algoritmos, recopila métricas de rendimiento 
(tiempo, pasos, asignaciones, backtrack) y genera reportes e insights para el informe final.
"""

import time
import json

# Importar funciones de utilidades y análisis.
from utils import copiarTablero, imprimirTablero
from algoritmos import fuerzaBruta, backtracking, forwardChecking

# Ejecutar un algoritmo y medir sus métricas.
def ejecutarAlgoritmo(nombreClave: str, tableroOriginal: list[list[int]]) -> dict:
    """
    Ejecuta un algoritmo sobre una copia del tablero y registra métricas.

    Args:
        nombreClave: 'fuerzaBruta', 'backtracking' o 'forwardChecking'.
        tableroOriginal: Tablero inicial sin modificar.
    Returns:
        Diccionario con todos los resultados y métricas del algoritmo.
    """

    tablero = copiarTablero(tableroOriginal)
    pasos= []

    # Mapear clave a función y nombre.
    funciones = {
        "fuerzaBruta": lambda t, p: fuerzaBruta(t, p),
        "backtracking": lambda t, p: backtracking(t, p),
        "forwardChecking": lambda t, p: forwardChecking(t, pasos = p),
    }
    nombreAlgoritmo = {
        "fuerzaBruta": "Fuerza Bruta",
        "backtracking": "Backtracking Básico",
        "forwardChecking": "Backtracking + FC + MRV",
    }

    # Medir tiempo de ejecución.
    inicio = time.perf_counter()
    exito = funciones[nombreClave](tablero, pasos)
    fin = time.perf_counter()

    # Calcular métricas de pasos, asignaciones y retrocesos.
    asignaciones = sum(1 for p in pasos if p["tipo"] == "asignar")
    retrocesos = sum (1 for p in pasos if p["tipo"] == "deshacer")
    eficiencia = round(asignaciones / max(len(pasos), 1) * 100, 1)

    return {
        "clave": nombreClave,
        "nombre": nombreAlgoritmo[nombreClave],
        "exito": exito,
        "solucion": tablero if exito else None,
        "tiempoMS": round((fin - inicio) * 1000, 4),
        "pasosTotal": len(pasos),
        "asignaciones": asignaciones,
        "retrocesos": retrocesos,
        "eficiencia%": eficiencia,
        "pasos": pasos,
    }

# Ejecutar los tres algoritmos y recopilar resultados.
def compararAlgoritmos(tablero: list[list[int]]) -> dict:
    """
    Ejecuta los tres algoritmos y devuelve un diccionario con todos
    los resultados ordenados para análisis y visualización.

    Args:
        tablero: Sudoku inicial (0 = celda vacía).
    Returns:
        Diccionario {clave: resultados} para cada algoritmo.
    """

    claves = ["fuerzaBruta", "backtracking", "forwardChecking"]
    return {c: ejecutarAlgoritmo(c, tablero) for c in claves}

# REPORTES EN CONSOLA
# Imprimir reporte individual de cada algoritmo.
def reporteIndividual(respuesta: dict) -> None:
    """
    Imprime el reporte completo de un algoritmo:
    estado, métricas y tablero solución.

    Args:
        respuesta: Resultado devuelto por ejecutarAlgoritmo().
    """

    estado = "ENCONTRADA" if respuesta["exito"] else "SIN SOLUCIÓN"
    print(f"\n{'═'*54}")
    print(f"  {respuesta['nombre']}")
    print(f"{'═'*54}")
    print(f"  Estado:        {estado}")
    print(f"  Tiempo:        {respuesta['tiempoMS']} ms")
    print(f"  Pasos totales: {respuesta['pasosTotal']:,}")
    print(f"  Asignaciones:  {respuesta['asignaciones']:,}")
    print(f"  Retrocesos:    {respuesta['retrocesos']:,}")
    print(f"  Eficiencia:    {respuesta['eficiencia%']}%  (asignaciones / total pasos)")

    if respuesta["exito"]:
        imprimirTablero(respuesta["solucion"], "Solución:")

# Imprimir tabla comparativa de los tres algoritmos.
def tablaComparativa(resultados: dict) -> None:
    """
    Imprime una tabla de comparación lado a lado de los tres algoritmos.

    Args:
        resultados: Salida de compararAlgoritmos().
    """

    print(f"\n{'═'*72}")
    print("  TABLA COMPARATIVA DE ALGORITMOS")
    print(f"{'═'*72}")

    columnas = 22  # ancho de cada columna de algoritmo
    COLS = ["fuerzaBruta", "backtracking", "forwardChecking"]
    nombresCortos = ["Fuerza Bruta", "Backtracking", "BT + FC + MRV"]

    # Encabezado con nombres de algoritmos.
    print(f"  {'Métrica':<22}", end = "")
    for n in nombresCortos:
        print(f"  {n:^{columnas}}", end = "")
    print()

    print(f"  {'─'*22}", end ="")
    for _ in COLS:
        print(f"  {'─'*columnas}", end = "")
    print()

    # Filas de métricas con formato.
    metricas = [
        ("Tiempo (ms)", lambda r: f"{r['tiempoMS']}"),
        ("Pasos totales", lambda r: f"{r['pasosTotal']:,}"),
        ("Asignaciones", lambda r: f"{r['asignaciones']:,}"),
        ("Retrocesos", lambda r: f"{r['retrocesos']:,}"),
        ("Eficiencia (%)", lambda r: f"{r['eficiencia%']}"),
    ]

    for etiqueta, extractor in metricas:
        print(f"  {etiqueta:<22}", end = "")
        for clave in COLS:
            valor = extractor(resultados[clave])
            print(f"  {valor:^{columnas}}", end = "")
        print()

    print(f"  {'─'*22}", end ="")
    for _ in COLS:
        print(f"  {'─'*columnas}", end = "")
    print()

# Exportar resultados a JSON para visualización HTML.
def exportarJSON(tablero: list[list[int]], resultados: dict, ruta: str = "sudokuDatos.json") -> None:
    """
    Exporta todos los resultados a un archivo JSON que puede ser 
    cargado por el visualizador HTML para animar los pasos.

    Args:
        tablero: Tablero inicial.
        resultados: Salida de compararAlgoritmos().
        ruta: Ruta del archivo de salida.
    """

    # Limitar para no generar JSONs masivos.
    MAXPASOS = 5000

    # Construir archivo JSON con toda la información relevante.
    datos = {
        "tablero_inicial": tablero,
        "algoritmos": {
            clave: {
                "nombre": respuesta["nombre"],
                "exito": respuesta["exito"],
                "solucion": respuesta["solucion"],
                "tiempoMS": respuesta["tiempoMS"],
                "pasosTotal": respuesta["pasosTotal"],
                "asignaciones": respuesta["asignaciones"],
                "retrocesos": respuesta["retrocesos"],
                "eficiencia%": respuesta["eficiencia%"],
                "pasos": respuesta["pasos"][:MAXPASOS],
            }
            for clave, respuesta in resultados.items()
        }
    }

    # Guardar JSON con formato legible.
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)

    print(f"\n  Datos exportados en - {ruta}")
    print(f"  (disponibles para el visualizador HTML)")
