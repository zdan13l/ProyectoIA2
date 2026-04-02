# Sudoku CSP

Proyecto aplicativo sobre resolucion de Sudoku usando tecnicas de satisfaccion de restricciones (CSP).

## Descripcion

Este proyecto implementa y compara tres enfoques para resolver un Sudoku:

1. Fuerza bruta.
2. Backtracking basico.
3. Backtracking con Forward Checking y MRV.

Ademas, calcula metricas de ejecucion, imprime reportes en consola y exporta los resultados a JSON para su visualizacion.

## Integrantes

- Nicolas Castaneda Vargas
- Juan Daniel Ortiz Quecan
- Nicolas Torres Roa
- Juan David Rincon Munoz

## Requisitos

- Python 3.10 o superior.

## Estructura del proyecto

- `sudokuMain.py`: punto de entrada del programa.
- `utils.py`: funciones auxiliares de validacion, copia e impresion.
- `algoritmos.py`: implementacion de los algoritmos de solucion.
- `analisis.py`: ejecucion, metricas, tablas y exportacion de resultados.
- `sudokuVisualizador.html`: visualizador animado de los pasos.

## Como ejecutar

Desde la carpeta del proyecto, ejecuta:

```bash
python sudokuMain.py
```

## Flujo del programa

1. Muestra el tablero inicial.
2. Ejecuta los tres algoritmos sobre una copia del tablero.
3. Imprime un reporte individual para cada algoritmo.
4. Muestra una tabla comparativa de resultados.
5. Presenta un resumen final con la informacion de cada algoritmo.
6. Exporta los datos a `sudokuDatos.json`.

## Algoritmos implementados

### 1. Fuerza bruta

Prueba numeros del 1 al 9 en cada celda vacia y retrocede cuando una rama no conduce a solucion.

### 2. Backtracking basico

Solo intenta valores que cumplen las restricciones actuales del tablero, lo que reduce ramas invalidas.

### 3. Backtracking + Forward Checking + MRV

Combina:

- Backtracking: retroceso ante conflictos.
- Forward Checking: actualiza los dominios de las celdas vecinas tras cada asignacion.
- MRV (Minimum Remaining Values): elige primero la celda con menos opciones posibles.

## Salidas del programa

El programa genera en consola:

- Tablero inicial.
- Reporte individual por algoritmo.
- Tabla comparativa de metricas.

Ademas, exporta un archivo JSON con:

- Tablero inicial.
- Resultado de cada algoritmo.
- Tiempo de ejecucion.
- Numero de pasos.
- Asignaciones y retrocesos.
- Solucion encontrada, si existe.

## Archivo JSON generado

El archivo de salida por defecto es:

```bash
sudokuDatos.json
```

Este archivo puede ser consumido por el visualizador HTML para animar la resolucion paso a paso.

## Notas

- El tablero se representa con `0` en las celdas vacias.
- Los algoritmos trabajan sobre copias del tablero para no modificar el original.
- Si el Sudoku tiene solucion, esta queda almacenada en la salida de cada algoritmo.
