import math


def validar_numero(valor, nombre="Valor"):
    """
    Verifica que el dato sea un número real finito.
    """

    try:
        numero = float(valor)

    except (ValueError, TypeError):
        raise ValueError(f"{nombre} debe ser un número válido.")

    if not math.isfinite(numero):
        raise ValueError(f"{nombre} debe ser un número finito.")

    return numero


def validar_entero(valor, nombre="Valor", minimo=0):
    """
    Verifica que el dato sea un número entero
    mayor o igual al mínimo establecido.
    """

    numero = validar_numero(valor, nombre)

    if not numero.is_integer():
        raise ValueError(f"{nombre} debe ser un número entero.")

    numero = int(numero)

    if numero < minimo:
        raise ValueError(
            f"{nombre} debe ser mayor o igual a {minimo}."
        )

    return numero


def validar_tolerancia(tolerancia):
    """
    Verifica que la tolerancia sea positiva.
    """

    tolerancia = validar_numero(tolerancia, "Tolerancia")

    if tolerancia <= 0:
        raise ValueError("La tolerancia debe ser mayor que cero.")

    return tolerancia


def validar_intervalo(a, b):
    """
    Verifica que el extremo izquierdo sea
    menor que el extremo derecho.
    """

    a = validar_numero(a, "Extremo izquierdo")
    b = validar_numero(b, "Extremo derecho")

    if a >= b:
        raise ValueError("El intervalo debe cumplir a < b.")

    return a, b


def validar_nodos(nodos):
    """
    Verifica que los nodos de interpolación
    sean números y no estén repetidos.
    """

    nodos = [
        validar_numero(nodo, "Nodo")
        for nodo in nodos
    ]

    if len(nodos) < 2:
        raise ValueError("Debe ingresar al menos dos nodos.")

    if len(set(nodos)) != len(nodos):
        raise ValueError("Los nodos no pueden estar repetidos.")

    return nodos


def validar_puntos(nodos, valores):
    """
    Verifica los puntos de interpolación.
    """

    nodos = validar_nodos(nodos)

    valores = [
        validar_numero(valor, "Valor de y")
        for valor in valores
    ]

    if len(nodos) != len(valores):
        raise ValueError(
            "La cantidad de valores de x e y debe ser igual."
        )

    return nodos, valores

def validar_nodos(nodos):
    """
    Valida los valores de x utilizados
    en la interpolación.
    """

    if len(nodos) < 2:
        raise ValueError(
            "Se necesitan al menos dos nodos."
        )

    nodos = [
        validar_numero(valor, f"x{i}")
        for i, valor in enumerate(nodos)
    ]

    if len(set(nodos)) != len(nodos):
        raise ValueError(
            "Los nodos de interpolación no pueden repetirse."
        )

    return nodos


def validar_puntos(nodos, valores):
    """
    Valida los nodos x y sus correspondientes
    valores y.
    """

    nodos = validar_nodos(nodos)

    if len(nodos) != len(valores):
        raise ValueError(
            "La cantidad de valores x e y debe ser igual."
        )

    valores = [
        validar_numero(valor, f"y{i}")
        for i, valor in enumerate(valores)
    ]

    return nodos, valores
