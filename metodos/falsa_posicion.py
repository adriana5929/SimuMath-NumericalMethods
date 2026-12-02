from utilidades.funciones import (
    interpretar_funcion,
    evaluar_funcion
)

from utilidades.validaciones import (
    validar_intervalo,
    validar_numero,
    validar_tolerancia,
    validar_entero
)


def calcular_falsa_posicion(
    funcion_texto,
    a,
    b,
    tolerancia=1e-5,
    max_iteraciones=100
):
    """
    Encuentra una raíz mediante el método
    de falsa posición o Regula Falsi.
    """

    # Interpretar la función
    funcion = interpretar_funcion(funcion_texto)

    # Validar los datos
    a, b = validar_intervalo(a, b)

    tolerancia = validar_tolerancia(tolerancia)

    max_iteraciones = validar_entero(
        max_iteraciones,
        "Máximo de iteraciones",
        1
    )

    intervalo_inicial = (a, b)

    # Evaluar los extremos
    fa = evaluar_funcion(funcion, a)
    fb = evaluar_funcion(funcion, b)

    pasos = []

    convergencia = False

    mensaje = "No se alcanzó la tolerancia solicitada."

    p = b
    fp = fb

    p_anterior = None

    error_absoluto = None
    error_relativo = None
    error_porcentual = None

    # Verificar si algún extremo es raíz
    if fa == 0 or fb == 0:

        p = a if fa == 0 else b
        fp = 0.0

        convergencia = True
        error_absoluto = 0.0

        if p != 0:
            error_relativo = 0.0
            error_porcentual = 0.0

        mensaje = "Se encontró una raíz en un extremo."

    else:

        # Verificar cambio de signo
        if (fa > 0) == (fb > 0):

            raise ValueError(
                "La función debe tener signos diferentes "
                "en los extremos del intervalo."
            )

        for n in range(1, max_iteraciones + 1):

            # Calcular denominador
            denominador = fb - fa

            if denominador == 0:

                mensaje = "El denominador es cero."

                break

            # Fórmula de falsa posición
            p = b - (
                fb * (b - a) / denominador
            )

            p = validar_numero(
                p, "Nueva aproximación"
            )

            # Evaluar la función
            fp = evaluar_funcion(funcion, p)

            # Inicializar errores
            error_absoluto = None
            error_relativo = None
            error_porcentual = None

            # Calcular errores entre iteraciones
            if p_anterior is not None:

                error_absoluto = abs(
                    p - p_anterior
                )

                if p != 0:

                    error_relativo = (
                        error_absoluto / abs(p)
                    )

                    error_porcentual = (
                        error_relativo * 100
                    )

            # Guardar los datos de la iteración
            pasos.append({
                "iteracion": n,
                "a": a,
                "b": b,
                "fa": fa,
                "fb": fb,
                "p": p,
                "fp": fp,
                "error_absoluto": error_absoluto,
                "error_relativo": error_relativo,
                "error_porcentual": error_porcentual
            })

            # Verificar si encontramos una raíz
            if fp == 0:

                convergencia = True

                mensaje = "Se encontró una raíz."

                break

            # Criterio de parada
            if (
                error_absoluto is not None
                and error_absoluto <= tolerancia
                and abs(fp) <= tolerancia
            ):

                convergencia = True

                mensaje = (
                    "Se alcanzó el criterio de parada."
                )

                break

            # Detectar estancamiento numérico
            if p == a or p == b:

                mensaje = (
                    "El método se estancó debido "
                    "a la precisión numérica."
                )

                break

            # Actualizar el intervalo
            if (fa > 0) != (fp > 0):

                b = p
                fb = fp

            else:

                a = p
                fa = fp

            p_anterior = p

    # Retornar los resultados
    return {
        "metodo": "Falsa posición",
        "funcion": funcion,
        "intervalo_inicial": intervalo_inicial,
        "raiz": p,
        "valor_funcion": fp,
        "iteraciones": len(pasos),
        "error_absoluto": error_absoluto,
        "error_relativo": error_relativo,
        "error_porcentual": error_porcentual,
        "convergencia": convergencia,
        "mensaje": mensaje,
        "pasos": pasos
    }