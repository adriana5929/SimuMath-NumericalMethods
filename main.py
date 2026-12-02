from utilidades.funciones import (
    interpretar_funcion,
    evaluar_funcion,
    derivar_funcion
)

from metodos.errores import calcular_errores


def main():

    print("=" * 50)
    print("SIMUMATH - SIMULADOR DE MÉTODOS NUMÉRICOS")
    print("=" * 50)

    # Prueba de funciones matemáticas

    print("\nPRUEBA 1: FUNCIONES MATEMÁTICAS")

    funcion = interpretar_funcion("x^2 - 2")

    print("Función:", funcion)

    print("f(2):", evaluar_funcion(funcion, 2))

    print("Derivada:", derivar_funcion(funcion))


    # Prueba de teoría del error

    print("\nPRUEBA 2: TEORÍA DEL ERROR")

    resultado = calcular_errores(3.0, 3.1)

    print("Valor exacto:", resultado["valor_exacto"])

    print("Valor aproximado:", resultado["valor_aproximado"])

    print(
        "Error absoluto:",
        f'{resultado["error_absoluto"]:.10f}'
    )

    print(
        "Error relativo:",
        f'{resultado["error_relativo"]:.10f}'
    )

    print(
        "Error porcentual:",
        f'{resultado["error_porcentual"]:.4f}%'
    )


if __name__ == "__main__":
    main()
