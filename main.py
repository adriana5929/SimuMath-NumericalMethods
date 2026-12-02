from utilidades.funciones import (
    interpretar_funcion,
    evaluar_funcion,
    derivar_funcion
)

from metodos.errores import calcular_errores
from metodos.biseccion import calcular_biseccion

from metodos.newton_raphson import calcular_newton_raphson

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

def prueba_biseccion():

    print("\nPRUEBA 5: MÉTODO DE BISECCIÓN")

    resultado = calcular_biseccion(
        funcion_texto="x^3 - x - 2",
        a=1,
        b=2,
        tolerancia=1e-5,
        max_iteraciones=100
    )

    print("Función:", resultado["funcion"])

    print("\nTABLA DE ITERACIONES")

    print(
        f'{"n":>3} '
        f'{"a":>12} '
        f'{"b":>12} '
        f'{"p":>12} '
        f'{"f(p)":>12} '
        f'{"Cota error":>12}'
    )

    for paso in resultado["pasos"]:

        print(
            f'{paso["iteracion"]:>3} '
            f'{paso["a"]:>12.8f} '
            f'{paso["b"]:>12.8f} '
            f'{paso["p"]:>12.8f} '
            f'{paso["fp"]:>12.8f} '
            f'{paso["cota_error"]:>12.8f}'
        )

    print("\nRESULTADOS")

    print("Raíz aproximada:", resultado["raiz"])

    print("f(p):", resultado["valor_funcion"])

    print("Iteraciones:", resultado["iteraciones"])

    print("Cota del error:", resultado["cota_error"])

    print("Convergencia:", resultado["convergencia"])

    print("Mensaje:", resultado["mensaje"])


def prueba_newton_raphson():

    print("\nPRUEBA 6: MÉTODO DE NEWTON-RAPHSON")

    resultado = calcular_newton_raphson(
        funcion_texto="x^3 - x - 2",
        p0=1.5,
        tolerancia=1e-5,
        max_iteraciones=100
    )

    print("Función:", resultado["funcion"])

    print("Derivada:", resultado["derivada"])

    print("\nTABLA DE ITERACIONES")

    print(
        f'{"n":>3} '
        f'{"p anterior":>12} '
        f'{"f(p ant.)":>12} '
        f'{"Derivada":>12} '
        f'{"p nuevo":>12} '
        f'{"Error":>12}'
    )

    for paso in resultado["pasos"]:

        print(
            f'{paso["iteracion"]:>3} '
            f'{paso["p_anterior"]:>12.8f} '
            f'{paso["f_p_anterior"]:>12.8f} '
            f'{paso["derivada_p_anterior"]:>12.8f} '
            f'{paso["p"]:>12.8f} '
            f'{paso["error_absoluto"]:>12.8f}'
        )

    print("\nRESULTADOS")

    print("Raíz aproximada:", resultado["raiz"])

    print("f(p):", resultado["valor_funcion"])

    print("Iteraciones:", resultado["iteraciones"])

    print("Error absoluto aproximado:",
          resultado["error_absoluto"])

    print("Convergencia:", resultado["convergencia"])

    print("Mensaje:", resultado["mensaje"])



def main():

    print("=" * 50)
    print("SIMUMATH - SIMULADOR DE MÉTODOS NUMÉRICOS")
    print("=" * 50)

    prueba_funciones()

    prueba_errores()

    prueba_binarios()

    prueba_taylor()

    prueba_biseccion()

    prueba_newton_raphson()


if __name__ == "__main__":
    main()

