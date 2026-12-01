"""
Fase 5 - Evaluación Final POA (Problema 1)
Curso: Fundamentos de Programación (213022) - UNAD
Descripción: Evalúa el nivel de compromiso de sesiones de clientes a partir
de una matriz [ID del Cliente, Duración en segundos, Número de clics].
"""


def clasificar_compromiso(duracion_segundos: int, clics: int) -> str:
    """
    Calcula el nivel de compromiso de una sesión según duración y clics.

    Reglas:
    - 'Alto': duración > 180 s y clics > 8
    - 'Bajo': duración < 60 s o clics < 3
    - 'Medio': cualquier otro caso
    """
    if duracion_segundos < 60 or clics < 3:
        return "Bajo"
    if duracion_segundos > 180 and clics > 8:
        return "Alto"
    return "Medio"


def generar_informe_sesiones(sesiones: list[list]) -> None:
    """Imprime en consola el informe de compromiso por cada sesión."""
    print("=" * 45)
    print("INFORME DE COMPROMISO DE SESIONES DE CLIENTES")
    print("=" * 45)
    print(f"{'ID Cliente':<15} {'Nivel de Compromiso':<20}")
    print("-" * 45)

    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15} {nivel:<20}")

    print("=" * 45)


def main() -> None:
    # Matriz con al menos 5 sesiones: [ID del Cliente, Duración (s), Clics]
    matriz_sesiones = [
        ["CLI-001", 240, 12],  # Alto (>180 s y >8 clics)
        ["CLI-002", 45, 6],    # Bajo (<60 s)
        ["CLI-003", 120, 5],   # Medio
        ["CLI-004", 190, 2],   # Bajo (<3 clics)
        ["CLI-005", 200, 8],   # Medio (clics no es >8)
        ["CLI-006", 75, 4],    # Medio
    ]

    generar_informe_sesiones(matriz_sesiones)


if __name__ == "__main__":
    main()