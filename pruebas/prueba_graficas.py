import tkinter as tk

from tkinter import ttk

from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg,
    NavigationToolbar2Tk
)

from metodos.biseccion import calcular_biseccion

from metodos.newton_raphson import (
    calcular_newton_raphson
)

from metodos.secante import calcular_secante

from metodos.falsa_posicion import (
    calcular_falsa_posicion
)

from metodos.taylor import calcular_taylor

from metodos.lagrange import calcular_lagrange

from metodos.diferencias_divididas import (
    calcular_diferencias_divididas
)

from utilidades.graficas import (
    graficar_raices,
    graficar_convergencia,
    graficar_taylor,
    graficar_interpolacion
)


def agregar_grafica(notebook, titulo, figura):

    frame = ttk.Frame(notebook)

    notebook.add(
        frame,
        text=titulo
    )

    canvas = FigureCanvasTkAgg(
        figura,
        master=frame
    )

    canvas.draw()

    toolbar = NavigationToolbar2Tk(
        canvas,
        frame
    )

    toolbar.update()

    canvas.get_tk_widget().pack(
        fill="both",
        expand=True
    )


def main():

    ventana = tk.Tk()

    ventana.title(
        "SimuMath - Pruebas de gráficas"
    )

    ventana.geometry("1100x700")

    notebook = ttk.Notebook(ventana)

    notebook.pack(
        fill="both",
        expand=True
    )

    # Bisección
    biseccion = calcular_biseccion(
        "x^3 - x - 2",
        1,
        2
    )

    agregar_grafica(
        notebook,
        "Bisección",
        graficar_raices(
            biseccion,
            "Bisección",
            iteracion=1
        )
    )

    # Newton-Raphson
    newton = calcular_newton_raphson(
        "x^3 - x - 2",
        1.5
    )

    agregar_grafica(
        notebook,
        "Newton",
        graficar_raices(
            newton,
            "Newton-Raphson",
            iteracion=1
        )
    )

    # Secante
    secante = calcular_secante(
        "x^3 - x - 2",
        1,
        2
    )

    agregar_grafica(
        notebook,
        "Secante",
        graficar_raices(
            secante,
            "Secante",
            iteracion=1
        )
    )

    # Falsa posición
    falsa_posicion = calcular_falsa_posicion(
        "x^3 - x - 2",
        1,
        2
    )

    agregar_grafica(
        notebook,
        "Falsa posición",
        graficar_raices(
            falsa_posicion,
            "Falsa posición",
            iteracion=1
        )
    )

    # Convergencia
    agregar_grafica(
        notebook,
        "Convergencia",
        graficar_convergencia(
            biseccion,
            tolerancia=1e-5
        )
    )

    # Taylor
    taylor = calcular_taylor(
        funcion_texto="exp(x)",
        centro=0,
        grado=3,
        punto=0.5
    )

    agregar_grafica(
        notebook,
        "Taylor",
        graficar_taylor(taylor)
    )

    # Lagrange
    lagrange = calcular_lagrange(
        nodos=[0, 0.6, 0.9],
        punto=0.45,
        funcion_texto="cos(x)"
    )

    agregar_grafica(
        notebook,
        "Lagrange",
        graficar_interpolacion(lagrange)
    )

    # Diferencias divididas
    diferencias = calcular_diferencias_divididas(
        nodos=[0, 0.6, 0.9],
        punto=0.45,
        funcion_texto="cos(x)"
    )

    agregar_grafica(
        notebook,
        "Diferencias divididas",
        graficar_interpolacion(diferencias)
    )

    ventana.mainloop()


if __name__ == "__main__":
    main()