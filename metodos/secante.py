from utilidades.funciones import (
    interpretar_funcion,
    evaluar_funcion
)

from utilidades.validaciones import (
    validar_numero,
    validar_tolerancia,
    validar_entero
)


def calcular_secante(
    funcion_texto,
    p0,
    p1,
    tolerancia=1e-5,
    max_iteraciones=100
):
    """
    Encuentra una raíz mediante el método
    de la secante.
    """

    # Interpretar la función
    funcion = interpretar_funcion(funcion_texto)

    # Validar los datos
    p0 = validar_numero(p0, "Primera aproximación")
    p1 = validar_numero(p1, "Segunda aproximación")

    tolerancia = validar_tolerancia(tolerancia)

    max_iteraciones = validar_entero(
        max_iteraciones,
        "Máximo de iteraciones",
        1
    )

    if p0 == p1:
        raise ValueError(
            "Las aproximaciones iniciales deben ser diferentes."
        )

    aproximaciones_iniciales = (p0, p1)

    # Evaluar las aproximaciones iniciales
    f0 = evaluar_funcion(funcion, p0)
    f1 = evaluar_funcion(funcion, p1)

    pasos = []

    convergencia = False

    mensaje = "No se alcanzó la tolerancia solicitada."

    p = p1
    fp = f1

    error_absoluto = None
    error_relativo = None
    error_porcentual = None

    # Verificar si una aproximación inicial es raíz
    if f0 == 0 or f1 == 0:

        p = p0 if f0 == 0 else p1
        fp = 0.0

        convergencia = True
        error_absoluto = 0.0

        if p != 0:
            error_relativo = 0.0
            error_porcentual = 0.0

        mensaje = "Una aproximación inicial es raíz."

    else:

        for n in range(1, max_iteraciones + 1):

            # Calcular el denominador
            denominador = f1 - f0

            # Evitar división entre cero
            if denominador == 0:

                mensaje = (
                    "El denominador es cero. "
                    "No se puede continuar."
                )

                break

            # Fórmula del método de la secante
            p = p1 - (
                f1 * (p1 - p0) / denominador
            )

            p = validar_numero(
                p, "Nueva aproximación"
            )

            # Evaluar la nueva aproximación
            fp = evaluar_funcion(funcion, p)

            # Calcular errores aproximados
            error_absoluto = abs(p - p1)

            error_relativo = None
            error_porcentual = None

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
                "p0": p0,
                "p1": p1,
                "f0": f0,
                "f1": f1,
                "p": p,
                "fp": fp,
                "error_absoluto": error_absoluto,
                "error_relativo": error_relativo,
                "error_porcentual": error_porcentual
            })

            # Criterio de parada
            if fp == 0 or (
                error_absoluto <= tolerancia
                or abs(fp) <= tolerancia
            ):

                convergencia = True

                mensaje = (
                    "Se alcanzó el criterio de parada."
                )

                break

            # Detectar estancamiento
            if p == p1:

                mensaje = (
                    "El método se estancó debido "
                    "a la precisión numérica."
                )

                break

            # Actualizar las aproximaciones
            p0 = p1
            f0 = f1

            p1 = p
            f1 = fp

    # Retornar los resultados
    return {
        "metodo": "Secante",
        "funcion": funcion,
        "aproximaciones_iniciales": aproximaciones_iniciales,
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


