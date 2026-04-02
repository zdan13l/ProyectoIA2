"""
algoritmos.py

Módulo principal con las implementaciones de los tres algoritmos para resolver Sudoku:
    1. fuerzaBruta - Fuerza Bruta.
    2. backtracking - Backtracking básico.
    3. forwardChecking - Backtracking + Forward Checking + MRV.

Cada función recibe el tablero y una lista 'pasos' opcional donde se registran las acciones 
realizadas (asignaciones y desasignaciones) para su posterior visualización.
"""

# Importar funciones auxiliares de utils.py.
from utils import esValido, encontrarCeldaVacia

#  Solución 1 - FUERZA BRUTA.
def fuerzaBruta(tablero: list[list[int]], pasos: list = None) -> bool:
    """
    Resuelve el sudoku por FUERZA BRUTA.

    Estrategia (búsqueda ciega):
        - Prueba todas las combinaciones posibles sin validar restricciones durante la búsqueda.
        - Solo al completar el tablero verifica si es una solución válida.
        - No poda ramas, explora el árbol completo sin inteligencia.

    Args:
        tablero: Matriz 9x9 modificada in-place (0 = vacío).
        pasos: Lista donde se registra cada asignación/deshacer.
    Returns:
        True, si encontró solución.
        False, si no existe.
    """

    # Caso base: no hay celdas vacías, solución encontrada.
    celda = encontrarCeldaVacia(tablero)
    if celda is None:
        return True

    fila, columna = celda

    # Intentar colocar cada número (1 al 9).
    for numero in range(1, 10):
        # Verificar si el número es válido en la celda actual.
        if esValido(tablero, fila, columna, numero):
            tablero[fila][columna] = numero

            if pasos is not None:
                pasos.append({
                    "fila": fila, "columna": columna, "valor": numero,
                    "tipo": "asignar", "algoritmo": "fuerza_bruta"
                })

            # Explorar recursivamente el resto del tablero.
            if fuerzaBruta(tablero, pasos):
                # Solución encontrada en el sub-árbol.
                return True

            # Sub-árbol sin solución, intentar siguiente número.
            tablero[fila][columna] = 0

            if pasos is not None:
                pasos.append({
                    "fila": fila, "columna": columna, "valor": 0,
                    "tipo": "deshacer", "algoritmo": "fuerza_bruta"
                })

    # Ningún número funcionó, retroceder.
    return False

# Solución 2 - BACKTRACKING BÁSICO.
def backtracking(tablero: list[list[int]], pasos: list = None) -> bool:
    """
    Resuelve el sudoku con BACKTRACKING BÁSICO.

    Estrategia (satisfacción de restricciones):
        - Si el problema está resuelto, devolver True.
        - Para cada opción válida (número 1-9 que cumple restricciones):
            1. Aplicar la opción al tablero.
            2. Recursar con el problema actualizado.
            3. Si la recursión devuelve True, solución encontrada.
            4. Si la recursión devuelve False, DESHACER la opción y continuar.
        - Si ninguna opción lleva a solución, devolver False.

    Args:
        tablero: Matriz 9x9 modificada in-place.
        pasos: Lista de pasos para visualización.
    Returns:
        True, si encontró solución.
        False, si no existe.
    """

    # Caso base: no hay celdas vacías, solución encontrada.
    celda = encontrarCeldaVacia(tablero)
    if celda is None:
        return True

    fila, columna = celda

    # Probar cada número del 1 al 9 que no viole restricciones.
    for numero in range(1, 10):
        # Verificar si el número es válido en la celda actual.
        if esValido(tablero, fila, columna, numero):
            # Colocar el número en el tablero.
            tablero[fila][columna] = numero

            if pasos is not None:
                pasos.append({
                    "fila": fila, "columna": columna, "valor": numero,
                    "tipo": "asignar", "algoritmo": "backtracking"
                })

            # Recursión, intentar resolver el resto del tablero con esta asignación.
            if backtracking(tablero, pasos):
                # Solución encontrada en el sub-árbol.
                return True
            
            # Sub-árbol sin solución, DESHACER la asignación y probar siguiente número.
            tablero[fila][columna] = 0
            
            if pasos is not None:
                pasos.append({
                    "fila": fila, "columna": columna, "valor": 0,
                    "tipo": "deshacer", "algoritmo": "backtracking"
                })

    # Ningún número válido llevó a solución, retroceder.
    return False

# Solución 3 - BACKTRACKING + FORWARD CHECKING + MRV.
def forwardChecking(tablero: list[list[int]], dominios: dict = None, pasos: list = None) -> bool:
    """
    Resuelve el sudoku con BACKTRACKING + FORWARD CHECKING + MRV.

    Estrategia (CSP avanzado): Combina tres técnicas CSP,
        1. Backtracking: retrocede al detectar conflictos.
        2. Forward Checking: tras cada asignación propaga restricciones a vecinos y detecta fallos futuros.
        3. MRV (heurística): siempre elige la celda con menos valores posibles, podando más el árbol de búsqueda.

    Args:
        tablero:  Matriz 9x9 modificada in-place.
        dominios: Dominios actuales (se inicializan automáticamente en la primera llamada si se pasa None).
        pasos: Lista de pasos para visualización.
    Returns:
        True, si encontró solución.
        False, si no existe.
    """

    # Inicializar dominios en la primera llamada.
    if dominios is None:
        dominios = inicializarDominios(tablero)

    # Caso base: no hay celdas vacías, solución encontrada.
    if not dominios:
        return True

    # Seleccionar la celda sin asignar con el dominio más pequeño (MRV).
    fila, columna = seleccionarMRV(dominios)

    # Intentar cada valor posible en el dominio de la celda seleccionada.
    for valor in sorted(dominios[(fila, columna)]):
        if esValido(tablero, fila, columna, valor):
            tablero[fila][columna] = valor
            if pasos is not None:
                pasos.append({
                    "fila": fila, "columna": columna, "valor": valor,
                    "tipo": "asignar", "algoritmo": "forward_checking"
                })

            # Propagar restricciones a vecinos y obtener nuevos dominios.
            nuevosDominios = forwardCheck(tablero, dominios, fila, columna, valor)

            if nuevosDominios is not None:
                # Continuar recursivamente con los nuevos dominios.
                if forwardChecking(tablero, nuevosDominios, pasos):
                    return True

            # Sub-árbol sin solución, DESHACER la asignación y probar siguiente valor.
            tablero[fila][columna] = 0
            if pasos is not None:
                pasos.append({
                    "fila": fila, "columna": columna, "valor": 0,
                    "tipo": "deshacer", "algoritmo": "forward_checking"
                })

    # Ningún valor del dominio llevó a solución, retroceder.
    return False

#  - FUNCIONES AUXILIARES PARA FORWARD CHECKING -
# Inicializar el tablero con una copia para evitar modificar el original.
def inicializarDominios(tablero: list[list[int]]) -> dict:
    """
    Construye el dominio inicial de cada celda vacía.

    El dominio de (f, c) = conjunto de números {1...9} que cumplen
    las restricciones con los valores ya fijos en el tablero.

    Args:
        tablero: Estado inicial del sudoku.
    Returns:
        Diccionario {(fila, columna): set(valores_posibles)}
    """

    dominios = {}
    for fila in range(9):
        for columna in range(9):
            if tablero[fila][columna] == 0:
                dominios[(fila, columna)] = {
                    numero for numero in range(1, 10)
                    if esValido(tablero, fila, columna, numero)
                }
    return dominios

# Heurística MRV, seleccionar la celda sin asignar con el dominio más pequeño.
def seleccionarMRV(dominios: dict) -> tuple[int, int]:
    """
    Heurística MRV (Minimum Remaining Values) - "fail-first".

    Elige la celda no asignada con el dominio más pequeño.
    Al explorar primero las celdas más restringidas se detectan
    los conflictos más rápido, podando más el árbol de búsqueda.

    Args:
        dominios: Dominios actuales de las celdas sin asignar.
    Returns:
        Tupla (fila, columna) de la celda con menos valores posibles.
    """
    return min(dominios, key=lambda celda: len(dominios[celda]))


def forwardCheck(tablero: list[list[int]], dominios: dict, 
                fila: int, columna: int, valor: int) -> dict | None:
    """
    Propaga la restricción de la asignación (fila, columna), valor
    hacia todas las celdas vecinas (misma fila, columna y bloque 3x3).

    Para cada vecina sin asignar: elimina 'valor' de su dominio.
    Si algún dominio queda vacío, la asignación es inconsistente
    y devuelve None para señalar fallo anticipado.

    Args:
        tablero: Estado actual.
        dominios: Dominios antes de la asignación.
        fila, columna: Celda recién asignada.
        valor: Valor asignado.
    Returns:
        Nuevos dominios actualizados, o None si hay dominio vacío.
    """

    # Copia independiente de dominios para no modificar el original.
    nuevos = {k: set(v) for k, v in dominios.items()}
    
    # Celda asignada ya no necesita dominio, eliminarla.
    nuevos.pop((fila, columna), None)

    # Identificar todas las celdas vecinas
    inicioFB = (fila // 3) * 3
    inicioCB = (columna // 3) * 3
    vecinas = set()

    # Agregar vecinos de la misma fila y columna.
    for i in range(9):
        vecinas.add((fila, i))
        vecinas.add((i, columna))
    
    # Agregar vecinos al mismo bloque 3x3.
    for filaBloque in range(inicioFB, inicioFB + 3):
        for columnaBloque in range(inicioCB, inicioCB + 3):
            vecinas.add((filaBloque, columnaBloque))
    vecinas.discard((fila, columna))

    # Propagar restricción: eliminar 'valor' del dominio de vecinas.
    for (filaVecina, columnaVecina) in vecinas:
        if (filaVecina, columnaVecina) in nuevos:
            nuevos[(filaVecina, columnaVecina)].discard(valor)
            if len(nuevos[(filaVecina, columnaVecina)]) == 0:
                # Dominio vacío, asignación inconsistente.
                return None
    
    # Todos los dominios actualizados sin quedar vacíos, devolver nuevos.
    return nuevos
