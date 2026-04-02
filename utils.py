"""
utils.py

Módulo de utilidades  y validaciones compartidas por todos los algoritmos.
Contiene: 
    - Validación de restricciones.
    - Búsqueda de celdas vacías.
    - Copia de tableros.
    - Impresión formateada.
"""

# Validar si colocar un número en una celda.
def esValido(tablero: list[list[int]], fila: int, columna: int, numero: int) -> bool:
    """
    Verifica si colocar 'numero' en (fila, columna) respeta las tres restricciones:
        - Sin repetición en fila
        - Sin repetición en columna
        - Sin repetición en subcuadrícula 3x3.

    Args:
        tablero: Estado actual del sudoku (0 = vacío).
        fila: Fila objetivo (0-8).
        columna: Columna objetivo (0-8).
        numero: Dígito a colocar (1-9).
    Returns:
        True, si la asignación es válida.
        False, si incumple alguna restricción.
    """

    # Restricción 1, fila.
    if numero in tablero[fila]:
        return False

    # Restricción 2, columna.
    for r in range(9):
        if tablero[r][columna] == numero:
            return False

    # Restricción 3, subcuadrícula 3x3.
    # Calcular esquina superior-izquierda de la caja.
    inicioFila = (fila // 3) * 3
    inicioColumna  = (columna  // 3) * 3
    for r in range(inicioFila, inicioFila + 3):
        for c in range(inicioColumna, inicioColumna + 3):
            if tablero[r][c] == numero:
                return False

    # Ninguna restricción violada, la asignación es válida.
    return True

# Buscar la primera celda vacía (valor 0) en orden de lectura.
def encontrarCeldaVacia(tablero: list[list[int]]) -> tuple[int, int] | None:
    """
    Devuelve la primera celda con valor 0 (izquierda -> derecha, arriba -> abajo).

    Args:
        tablero: Estado actual del sudoku.
    Returns:
        Tupla (fila, columna) o None si el tablero está completo.
    """

    for fila in range(9):
        for columna in range(9):
            if tablero[fila][columna] == 0:
                return (fila, columna)
    return None

# Crear una copia del tablero para evitar modificar el original durante la búsqueda.
def copiarTablero(tablero: list[list[int]]) -> list[list[int]]:
    """
    Devuelve una copia independiente del tablero para no alterar el original.

    Args:
        tablero: Matriz 9x9 a copiar.
    Returns:
        Nueva lista de listas con los mismos valores.
    """

    return [fila[:] for fila in tablero]

# Imprimir el tablero con formato visual, usando '.' para celdas vacías.
def imprimirTablero(tablero: list[list[int]], titulo: str = "") -> None:
    """
    Imprime el tablero en consola con separadores visuales de subcuadrícula.
    Los ceros se muestran como punto (.) para indicar celda vacía.

    Args:
        tablero: Matriz 9x9 del sudoku.
        titulo:  Texto opcional que se muestra antes del tablero.
    """

    separador = "+-------+-------+-------+"
    if titulo:
        print(f"\n  {titulo}")
    print(separador)

    for i, fila in enumerate(tablero):
        if i > 0 and i % 3 == 0:
            print(separador)
        linea = ""

        for j, valor in enumerate(fila):
            if j % 3 == 0:
                linea += "| "
            
            if valor != 0:
                linea += str(valor) + " "
            else:
                linea += "." + " "
        
        print(linea + "|")
    print(separador)

# Validar si el tablero está completo y es una solución válida.
def tableroValido(tablero: list[list[int]]) -> bool:
    """
    Verifica si un tablero completamente lleno es una solución válida.

    Args:
        tablero: Tablero 9x9 sin ceros.
    Returns:
        True si todas las filas, columnas y subcuadrículas tienen 1-9 sin repetir.
    """
    objetivo = set(range(1, 10))

    # Verificar filas.
    for fila in tablero:
        if set(fila) != objetivo:
            return False

    # Verificar columnas.
    for columna in range(9):
        if {tablero[fila][columna] for fila in range(9)} != objetivo:
            return False

    # Verificar subcuadrículas 3x3.
    for bloqueF in range(3):
        for bloqueC in range(3):
            bloque = {
                tablero[bloqueF*3 + subF][bloqueC*3 + subC]
                for subF in range(3) for subC in range(3)
            }
            
            if bloque != objetivo:
                return False
            
    # Bloque completo y válido.
    return True
