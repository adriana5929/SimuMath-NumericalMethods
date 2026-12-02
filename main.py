from utilidades.funciones import (
    interpretar_funcion,
    evaluar_funcion,
    derivar_funcion
)

from metodos.errores import calcular_errores

from metodos.binarios import (
    decimal_a_binario,
    binario_a_decimal
)

from metodos.taylor import calcular_taylor


def prueba_funciones():

    print("\nPRUEBA 1: FUNCIONES MATEMÁTICAS")

    funcion = interpretar_funcion("x^2 - 2")

    print("Función:", funcion)
    print("f(2):", evaluar_funcion(funcion, 2))
    print("Derivada:", derivar_funcion(funcion))


def prueba_errores():

    print("\nPRUEBA 2: TEORÍA DEL ERROR")

    resultado = calcular_errores(3.0, 3.1)

    print("Valor exacto:", resultado["valor_exacto"])
    print("Valor aproximado:", resultado["valor_aproximado"])
    print("Error absoluto:", resultado["error_absoluto"])
    print("Error relativo:", resultado["error_relativo"])
    print("Error porcentual:", resultado["error_porcentual"])


def prueba_binarios():

    print("\nPRUEBA 3: CONVERSIÓN BINARIA")

    resultado = decimal_a_binario(10.625)

    print("Número decimal:", resultado["decimal"])
    print("Número binario:", resultado["binario"])

    print("\nDivisiones sucesivas:")

    for paso in resultado["pasos_entero"]:

        print(
            f'{paso["dividendo"]} / 2 = '
            f'{paso["cociente"]}, '
            f'Residuo: {paso["residuo"]}'
        )

    print("\nMultiplicaciones sucesivas:")

    for paso in resultado["pasos_fraccion"]:

        print(
            f'{paso["fraccion"]} * 2 = '
            f'{paso["producto"]}, '
            f'Bit: {paso["bit"]}'
        )

    inversa = binario_a_decimal("1010.101")

    print("\nConversión inversa:")
    print("Binario:", inversa["binario"])
    print("Decimal:", inversa["decimal"])


def prueba_taylor():

    print("\nPRUEBA 4: POLINOMIO DE TAYLOR")

    resultado = calcular_taylor(
        funcion_texto="exp(x)",
        centro=0,
        grado=3,
        punto=0.5
    )

    print("Función:", resultado["funcion"])
    print("Centro:", resultado["centro"])
    print("Grado:", resultado["grado"])

    print("\nConstrucción del polinomio:")

    for paso in resultado["pasos"]:

        print(
            f'Orden: {paso["orden"]} | '
            f'Derivada: {paso["derivada"]} | '
            f'Coeficiente: {paso["coeficiente"]} | '
            f'Término: {paso["termino"]}'
        )

    print("\nPolinomio:", resultado["polinomio"])

    print(
        "Valor exacto:",
        f'{resultado["valor_exacto"]:.10f}'
    )

    print(
        "Valor aproximado:",
        f'{resultado["valor_aproximado"]:.10f}'
    )

    print(
        "Error absoluto:",
        f'{resultado["error_absoluto"]:.10f}'
    )

    print(
        "Error relativo:",
        resultado["error_relativo"]
    )

    print(
        "Error porcentual:",
        resultado["error_porcentual"]
    )

    print("M:", resultado["M"])

    if resultado["cota_error"] is not None:

        print(
            "Cota del error:",
            f'{resultado["cota_error"]:.10f}'
        )

    else:
        print("No fue posible determinar la cota.")


def main():

    print("=" * 50)
    print("SIMUMATH - SIMULADOR DE MÉTODOS NUMÉRICOS")
    print("=" * 50)

    prueba_funciones()

    prueba_errores()

    prueba_binarios()

    prueba_taylor()


if __name__ == "__main__":
    main()