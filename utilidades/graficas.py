import numpy as np

from matplotlib.figure import Figure

from utilidades.funciones import (
    convertir_funcion_numerica
)


# Colores de las gráficas
COLOR_FUNCION = "#1D63E9"
COLOR_POLINOMIO = "#12A88A"
COLOR_RAIZ = "#12A88A"
COLOR_PUNTOS = "#E58B18"


def crear_figura(titulo):
    """
    Crea una figura de Matplotlib
    con una configuración general.
    """

    figura = Figure(
        figsize=(7, 5),
        dpi=85,
        layout="tight",
        facecolor="#FFFFFF"
    )

    ax = figura.add_subplot(111)

    ax.set_facecolor("#FFFFFF")

    ax.set_title(titulo, fontsize=13, color="#102A56")
    ax.tick_params(colors="#536987")

    ax.set_xlabel("x")
    ax.set_ylabel("y")

    ax.axhline(
        0,
        color="#A7B7CC",
        linewidth=0.8
    )

    ax.axvline(
        0,
        color="#A7B7CC",
        linewidth=0.8
    )

    ax.grid(
        True,
        linestyle="--",
        alpha=0.3
    )

    return figura, ax


def generar_intervalo(puntos, margen=0.20):
    """
    Genera un intervalo para graficar
    a partir de los puntos importantes.
    """

    minimo = min(puntos)
    maximo = max(puntos)

    amplitud = maximo - minimo

    if amplitud == 0:
        amplitud = 2

    extension = amplitud * margen

    return (
        minimo - extension,
        maximo + extension
    )


def evaluar_curva(funcion, xs):
    """
    Evalúa una función en un arreglo
    de valores utilizando NumPy.
    """

    funcion_numerica = (
        convertir_funcion_numerica(funcion)
    )

    with np.errstate(all="ignore"):

        ys = funcion_numerica(xs)

    ys = np.asarray(ys, dtype=complex)

    # Manejar funciones constantes
    if ys.ndim == 0:

        ys = np.full(
            xs.shape,
            ys.item(),
            dtype=complex
        )

    # Descartar valores complejos
    ys = np.where(
        np.isclose(ys.imag, 0),
        ys.real,
        np.nan
    )

    # Descartar valores infinitos
    ys = np.where(
        np.isfinite(ys),
        ys,
        np.nan
    )

    return ys


def dibujar_funcion(
    ax,
    funcion,
    minimo,
    maximo,
    etiqueta="f(x)",
    color=COLOR_FUNCION,
    estilo="-"
):
    """
    Dibuja una función matemática
    sobre los ejes recibidos.
    """

    xs = np.linspace(
        minimo,
        maximo,
        300
    )

    ys = evaluar_curva(funcion, xs)

    ax.plot(
        xs,
        ys,
        color=color,
        linestyle=estilo,
        linewidth=2,
        label=etiqueta
    )

    return xs, ys
def graficar_raices(
    resultado,
    metodo,
    iteracion=None
):
    """
    Grafica los resultados de los métodos
    de búsqueda de raíces.
    """

    funcion = resultado["funcion"]
    raiz = resultado["raiz"]

    pasos = resultado["pasos"]

    figura, ax = crear_figura(
        f"Método de {metodo}"
    )

    puntos = [raiz]

    # Obtener los puntos iniciales
    if "intervalo_inicial" in resultado:

        puntos.extend(
            resultado["intervalo_inicial"]
        )

    elif "aproximacion_inicial" in resultado:

        puntos.append(
            resultado["aproximacion_inicial"]
        )

    elif "aproximaciones_iniciales" in resultado:

        puntos.extend(
            resultado["aproximaciones_iniciales"]
        )

    minimo, maximo = generar_intervalo(
        puntos,
        margen=0.35
    )

    # Dibujar la función original
    dibujar_funcion(
        ax,
        funcion,
        minimo,
        maximo
    )

    # Seleccionar la iteración
    paso = None

    if pasos:

        if iteracion is None:

            paso = pasos[-1]

        else:

            if not 1 <= iteracion <= len(pasos):

                raise ValueError(
                    "Número de iteración inválido."
                )

            paso = pasos[iteracion - 1]

    # Mostrar la aproximación seleccionada
    aproximacion = (
        paso["p"] if paso is not None else raiz
    )

    valor_funcion = (
        paso["fp"] if paso is not None
        else resultado["valor_funcion"]
    )

    ax.scatter(
        aproximacion,
        0,
        color=COLOR_RAIZ,
        s=65,
        zorder=5,
        label=f"Aproximación: {aproximacion:.6f}"
    )

    ax.scatter(
        aproximacion,
        valor_funcion,
        color=COLOR_PUNTOS,
        s=35,
        zorder=5,
        label="f(p)"
    )

    ax.plot(
        [aproximacion, aproximacion],
        [0, valor_funcion],
        color=COLOR_RAIZ,
        linestyle=":"
    )

    # Dibujar el procedimiento del método
    if paso is not None:

        if metodo == "Bisección":

            a = paso["a"]
            b = paso["b"]

            ax.axvspan(
                a,
                b,
                color=COLOR_RAIZ,
                alpha=0.12,
                label="Intervalo actual"
            )

            ax.axvline(
                a,
                color="#A7B7CC",
                linestyle="--"
            )

            ax.axvline(
                b,
                color="#A7B7CC",
                linestyle="--"
            )

        elif metodo == "Newton-Raphson":

            p0 = paso["p_anterior"]
            fp0 = paso["f_p_anterior"]

            pendiente = paso[
                "derivada_p_anterior"
            ]

            xs = np.linspace(
                minimo,
                maximo,
                100
            )

            tangente = (
                fp0 + pendiente * (xs - p0)
            )

            ax.plot(
                xs,
                tangente,
                color=COLOR_POLINOMIO,
                linestyle="--",
                label="Recta tangente"
            )

            ax.scatter(
                p0,
                fp0,
                color=COLOR_POLINOMIO,
                zorder=5
            )

        elif metodo in (
            "Secante",
            "Falsa posición"
        ):

            if metodo == "Secante":

                x0 = paso["p0"]
                x1 = paso["p1"]

                y0 = paso["f0"]
                y1 = paso["f1"]

            else:

                x0 = paso["a"]
                x1 = paso["b"]

                y0 = paso["fa"]
                y1 = paso["fb"]

                ax.axvspan(
                    x0,
                    x1,
                    color=COLOR_RAIZ,
                    alpha=0.12,
                    label="Intervalo actual"
                )

            pendiente = (
                (y1 - y0) / (x1 - x0)
            )

            xs = np.linspace(
                minimo,
                maximo,
                100
            )

            secante = (
                y0 + pendiente * (xs - x0)
            )

            ax.plot(
                xs,
                secante,
                color=COLOR_POLINOMIO,
                linestyle="--",
                label="Recta secante"
            )

            ax.scatter(
                [x0, x1],
                [y0, y1],
                color=COLOR_POLINOMIO,
                zorder=5
            )

        ax.set_title(
            f"{metodo} - Iteración "
            f'{paso["iteracion"]}'
        )

    ax.set_xlim(minimo, maximo)

    ax.legend(fontsize=8)

    return figura
def graficar_convergencia(
    resultado,
    tolerancia=None
):
    """
    Grafica el comportamiento del error
    durante las iteraciones.
    """

    figura, ax = crear_figura(
        "Convergencia del método"
    )

    iteraciones = []
    errores = []

    for paso in resultado["pasos"]:

        error = paso.get("cota_error")

        if error is None:

            error = paso.get(
                "error_absoluto"
            )

        if error is not None and error > 0:

            iteraciones.append(
                paso["iteracion"]
            )

            errores.append(error)

    if errores:

        ax.plot(
            iteraciones,
            errores,
            marker="o",
            color=COLOR_FUNCION,
            linewidth=2,
            label="Error"
        )

        ax.set_yscale("log")

    else:

        ax.text(
            0.5,
            0.5,
            "No hay errores positivos para graficar",
            transform=ax.transAxes,
            ha="center"
        )

    if tolerancia is not None:

        ax.axhline(
            tolerancia,
            color=COLOR_PUNTOS,
            linestyle="--",
            label="Tolerancia"
        )

    ax.set_xlabel("Iteración")

    ax.set_ylabel("Error")

    # Eliminar los ejes en cero,
    # porque usamos escala logarítmica
    for linea in ax.lines[:2]:

        linea.remove()

    if errores or tolerancia is not None:

        ax.legend()

    return figura

def graficar_taylor(resultado):
    """
    Grafica la función original y
    su polinomio de Taylor.
    """

    funcion = resultado["funcion"]

    polinomio = resultado[
        "polinomio_expandido"
    ]

    centro = resultado["centro"]
    punto = resultado["punto"]

    valor_exacto = resultado[
        "valor_exacto"
    ]

    valor_aproximado = resultado[
        "valor_aproximado"
    ]

    grado = resultado["grado"]

    figura, ax = crear_figura(
        f"Polinomio de Taylor de grado {grado}"
    )

    distancia = max(
        abs(punto - centro),
        1
    )

    minimo = centro - distancia * 1.5

    maximo = centro + distancia * 1.5

    # Graficar la función original
    dibujar_funcion(
        ax,
        funcion,
        minimo,
        maximo,
        etiqueta="Función original"
    )

    # Graficar el polinomio de Taylor
    dibujar_funcion(
        ax,
        polinomio,
        minimo,
        maximo,
        etiqueta=f"Taylor grado {grado}",
        color=COLOR_POLINOMIO,
        estilo="--"
    )

    # Centro de expansión
    ax.axvline(
        centro,
        color="#A7B7CC",
        linestyle=":",
        label=f"Centro: {centro}"
    )

    # Valor exacto
    ax.scatter(
        punto,
        valor_exacto,
        color=COLOR_FUNCION,
        s=60,
        zorder=5,
        label="Valor exacto"
    )

    # Valor aproximado
    ax.scatter(
        punto,
        valor_aproximado,
        color=COLOR_POLINOMIO,
        s=60,
        zorder=5,
        label="Valor aproximado"
    )

    # Representar el error
    ax.plot(
        [punto, punto],
        [valor_exacto, valor_aproximado],
        color=COLOR_PUNTOS,
        linewidth=2,
        label="Error absoluto"
    )

    ax.legend(fontsize=8)

    return figura

def graficar_interpolacion(resultado):
    """
    Grafica el polinomio de interpolación,
    los nodos y el punto aproximado.
    """

    metodo = resultado["metodo"]

    funcion = resultado["funcion"]

    polinomio = resultado[
        "polinomio_expandido"
    ]

    nodos = resultado["nodos"]

    valores = resultado["valores"]

    punto = resultado["punto"]

    valor_aproximado = resultado[
        "valor_aproximado"
    ]

    valor_exacto = resultado[
        "valor_exacto"
    ]

    figura, ax = crear_figura(
        f"Interpolación: {metodo}"
    )

    puntos = nodos + [punto]

    minimo, maximo = generar_intervalo(
        puntos,
        margen=0.15
    )

    # Graficar la función original
    # si fue proporcionada
    if funcion is not None:

        dibujar_funcion(
            ax,
            funcion,
            minimo,
            maximo,
            etiqueta="Función original"
        )

    # Graficar el polinomio
    dibujar_funcion(
        ax,
        polinomio,
        minimo,
        maximo,
        etiqueta="Polinomio de interpolación",
        color=COLOR_POLINOMIO,
        estilo="--"
    )

    # Graficar los nodos
    ax.scatter(
        nodos,
        valores,
        color=COLOR_RAIZ,
        s=65,
        zorder=5,
        label="Nodos de interpolación"
    )

    # Etiquetar los nodos
    for i, (xi, yi) in enumerate(
        zip(nodos, valores)
    ):

        ax.annotate(
            f"x{i}",
            (xi, yi),
            xytext=(5, 8),
            textcoords="offset points"
        )

    # Punto aproximado
    ax.scatter(
        punto,
        valor_aproximado,
        color=COLOR_PUNTOS,
        s=65,
        zorder=6,
        label="Valor aproximado"
    )

    # Línea vertical de referencia
    ax.axvline(
        punto,
        color="#A7B7CC",
        linestyle=":",
        alpha=0.6
    )

    # Mostrar el valor exacto
    # si conocemos la función
    if valor_exacto is not None:

        ax.scatter(
            punto,
            valor_exacto,
            color=COLOR_FUNCION,
            s=50,
            zorder=6,
            label="Valor exacto"
        )

        ax.plot(
            [punto, punto],
            [valor_exacto, valor_aproximado],
            color=COLOR_PUNTOS,
            linewidth=2
        )

    if resultado["extrapolacion"]:

        ax.set_title(
            f"{metodo} - Extrapolación"
        )

    ax.legend(fontsize=8)

    return figura


def graficar_ajuste_curvas(resultado):
    """Grafica los datos observados y el polinomio ajustado."""
    nodos = resultado["nodos"]
    minimo, maximo = generar_intervalo(nodos, margen=0.15)
    figura, ax = crear_figura(f"Ajuste polinómico de grado {resultado['grado']}")
    dibujar_funcion(ax, resultado["polinomio_expandido"], minimo, maximo,
                    etiqueta="Curva ajustada", color=COLOR_POLINOMIO, estilo="--")
    ax.scatter(nodos, resultado["valores"], color=COLOR_RAIZ, s=55,
               label="Datos observados", zorder=5)
    ax.scatter(nodos, resultado["valores_ajustados"], color=COLOR_PUNTOS,
               marker="x", s=55, label="Valores ajustados", zorder=6)
    ax.legend(fontsize=8)
    return figura




