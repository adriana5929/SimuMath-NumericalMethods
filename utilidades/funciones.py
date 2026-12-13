from functools import lru_cache

import sympy as sp

# Variable independiente de las funciones
x = sp.Symbol("x")


def interpretar_funcion(texto):
    """
    Convierte una cadena de texto en una
    expresión matemática de SymPy.
    """

    if not texto.strip():
        raise ValueError("Debe ingresar una función.")

    # Permitir que el usuario escriba potencias con ^
    texto = texto.replace("^", "**")

    # Funciones matemáticas reconocidas
    funciones = {
        "x": x,
        "sin": sp.sin,
        "sen": sp.sin,
        "cos": sp.cos,
        "tan": sp.tan,
        "exp": sp.exp,
        "ln": sp.log,
        "log": sp.log,
        "sqrt": sp.sqrt,
        "pi": sp.pi,
        "e": sp.E
    }

    try:
        expresion = sp.sympify(texto, locals=funciones)

        if not isinstance(expresion, sp.Expr):
            raise ValueError("Debe ingresar una expresión matemática.")

        if expresion.free_symbols - {x}:
            raise ValueError("Solo se permite la variable x.")

        return expresion

    except Exception as error:
        raise ValueError(
            f"Función matemática inválida: {error}"
        ) from error


def evaluar_funcion(funcion, valor):
    """
    Evalúa una función matemática en un punto.
    """

    resultado = funcion.subs(x, valor)

    if resultado.is_real is not True or resultado.is_finite is not True:
        raise ValueError("La función no tiene un valor real finito en ese punto.")

    return float(resultado)


def derivar_funcion(funcion, orden=1):
    """
    Calcula la derivada de una función.
    """

    return sp.diff(funcion, x, orden)


@lru_cache(maxsize=64)
def convertir_funcion_numerica(funcion):
    """
    Convierte una expresión de SymPy en una
    función numérica compatible con NumPy.
    """

    return sp.lambdify(x, funcion, modules="numpy")

