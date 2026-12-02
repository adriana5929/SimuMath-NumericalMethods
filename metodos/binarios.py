from utilidades.validaciones import (
    validar_numero,
    validar_entero
)


def convertir_entero_binario(numero):
    """
    Convierte la parte entera de un número decimal
    a binario mediante divisiones sucesivas.
    """

    numero = validar_entero(numero, "Número entero")

    pasos = []
    binario = ""

    if numero == 0:
        return "0", pasos

    while numero > 0:

        cociente = numero // 2
        residuo = numero % 2

        pasos.append({
            "dividendo": numero,
            "divisor": 2,
            "cociente": cociente,
            "residuo": residuo
        })

        binario = str(residuo) + binario

        numero = cociente

    return binario, pasos


def convertir_fraccion_binaria(fraccion, precision=10):
    """
    Convierte la parte fraccionaria a binario
    mediante multiplicaciones sucesivas.
    """

    fraccion = validar_numero(fraccion, "Fracción")
    precision = validar_entero(precision, "Precisión", 1)

    if not 0 <= fraccion < 1:
        raise ValueError("La fracción debe estar entre 0 y 1.")

    pasos = []
    binario = ""

    for i in range(precision):

        if fraccion == 0:
            break

        producto = fraccion * 2
        bit = int(producto)
        nueva_fraccion = producto - bit

        pasos.append({
            "iteracion": i + 1,
            "fraccion": fraccion,
            "producto": producto,
            "bit": bit,
            "nueva_fraccion": nueva_fraccion
        })

        binario += str(bit)

        fraccion = nueva_fraccion

    return binario, pasos, fraccion == 0


def decimal_a_binario(numero, precision=10):
    """
    Convierte un número decimal completo a binario.
    Admite números positivos y negativos.
    """

    numero = validar_numero(numero, "Número decimal")
    precision = validar_entero(precision, "Precisión", 1)

    signo = "-" if numero < 0 else ""

    valor = abs(numero)

    parte_entera = int(valor)
    parte_fraccionaria = valor - parte_entera

    entero_binario, pasos_entero = convertir_entero_binario(
        parte_entera
    )

    fraccion_binaria, pasos_fraccion, conversion_exacta = (
        convertir_fraccion_binaria(
            parte_fraccionaria,
            precision
        )
    )

    resultado = signo + entero_binario

    if fraccion_binaria:
        resultado += "." + fraccion_binaria

    return {
        "decimal": numero,
        "binario": resultado,
        "parte_entera": parte_entera,
        "parte_fraccionaria": parte_fraccionaria,
        "pasos_entero": pasos_entero,
        "pasos_fraccion": pasos_fraccion,
        "conversion_exacta": conversion_exacta
    }


def binario_a_decimal(binario):
    """
    Convierte un número binario a decimal
    utilizando potencias de 2.
    """

    binario = str(binario).strip()

    signo = -1 if binario.startswith("-") else 1

    if signo == -1:
        binario = binario[1:]

    if (
        not binario
        or binario == "."
        or binario.count(".") > 1
        or any(c not in "01." for c in binario)
    ):
        raise ValueError("Número binario inválido.")

    partes = binario.split(".")

    parte_entera = partes[0]

    parte_fraccionaria = (
        partes[1] if len(partes) == 2 else ""
    )

    resultado = 0
    pasos = []

    # Parte entera
    for i, bit in enumerate(reversed(parte_entera)):

        valor = int(bit) * 2 ** i

        resultado += valor

        pasos.append({
            "bit": int(bit),
            "exponente": i,
            "valor": valor
        })

    # Parte fraccionaria
    for i, bit in enumerate(parte_fraccionaria, start=1):

        valor = int(bit) * 2 ** (-i)

        resultado += valor

        pasos.append({
            "bit": int(bit),
            "exponente": -i,
            "valor": valor
        })

    return {
        "binario": ("-" if signo == -1 else "") + binario,
        "decimal": signo * resultado,
        "pasos": pasos
    }