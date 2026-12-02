from utilidades.validaciones import validar_numero


def error_absoluto(valor_exacto, valor_aproximado):
    """
    Calcula el error absoluto.
    """

    return abs(valor_exacto - valor_aproximado)


def error_relativo(valor_exacto, valor_aproximado):
    """
    Calcula el error relativo.
    """

    if valor_exacto == 0:
        return None

    return (
        error_absoluto(valor_exacto, valor_aproximado)
        / abs(valor_exacto)
    )


def error_porcentual(valor_exacto, valor_aproximado):
    """
    Calcula el error porcentual.
    """

    relativo = error_relativo(
        valor_exacto, valor_aproximado
    )

    if relativo is None:
        return None

    return relativo * 100


def calcular_errores(valor_exacto, valor_aproximado):
    """
    Calcula y retorna todos los errores.
    """

    valor_exacto = validar_numero(
        valor_exacto, "Valor exacto"
    )

    valor_aproximado = validar_numero(
        valor_aproximado, "Valor aproximado"
    )

    return {
        "valor_exacto": valor_exacto,
        "valor_aproximado": valor_aproximado,

        "error_absoluto": error_absoluto(
            valor_exacto, valor_aproximado
        ),

        "error_relativo": error_relativo(
            valor_exacto, valor_aproximado
        ),

        "error_porcentual": error_porcentual(
            valor_exacto, valor_aproximado
        )
    }
