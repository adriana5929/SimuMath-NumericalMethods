import customtkinter as ctk
from tkinter import messagebox

from interfaz.estilos import COLORES, FUENTES
from interfaz.componentes import (
    crear_encabezado,
    crear_tarjeta,
    crear_campo,
    crear_boton,
    crear_tarjeta_resultado,
    crear_tabla,
    llenar_tabla,
)
from interfaz.componentes_graficos import PanelGrafica
from interfaz.desplazamiento import Desplazable
from metodos.ajuste_curvas import calcular_ajuste_curvas
from utilidades.graficas import graficar_ajuste_curvas


class VistaAjusteCurvas(Desplazable):
    """Interfaz para ajustar una curva a datos tabulados."""

    def __init__(self, padre):
        super().__init__(padre, fg_color=COLORES["fondo"], corner_radius=0)
        self.grid_columnconfigure(0, weight=1)

        encabezado = crear_encabezado(
            self,
            "Ajuste de curvas",
            "Encuentra un polinomio que se aproxime a los datos "
            "por mínimos cuadrados.",
        )
        encabezado.grid(row=0, column=0, sticky="ew", padx=25, pady=(25, 15))

        self.crear_formulario()
        self.crear_resultados()
        self.crear_grafica()

    def crear_formulario(self):
        formulario = crear_tarjeta(self)
        formulario.grid(row=1, column=0, sticky="ew", padx=25, pady=10)
        formulario.grid_columnconfigure((0, 1), weight=1, uniform="datos")

        _, self.x_entry = crear_campo(
            formulario, "Valores x (separados por coma)", "Ej. 0, 1, 2, 3"
        )
        self.x_entry.master.grid(
            row=0, column=0, sticky="ew", padx=20, pady=(18, 10)
        )

        _, self.y_entry = crear_campo(
            formulario, "Valores y (separados por coma)", "Ej. 1, 2.1, 2.9, 4.2"
        )
        self.y_entry.master.grid(
            row=0, column=1, sticky="ew", padx=20, pady=(18, 10)
        )

        _, self.degree_entry = crear_campo(
            formulario, "Grado del polinomio", valor_inicial="1"
        )
        self.degree_entry.master.grid(
            row=1, column=0, sticky="ew", padx=20, pady=10
        )

        botones = ctk.CTkFrame(formulario, fg_color="transparent")
        botones.grid(row=1, column=1, sticky="w", padx=20, pady=10)
        crear_boton(
            botones, "Calcular ajuste", self.calcular, 180
        ).pack(side="left", padx=(0, 8))
        crear_boton(
            botones, "Cargar ejemplo", self.cargar_ejemplo, 150
        ).pack(side="left")

    def crear_resultados(self):
        salida = crear_tarjeta(self)
        salida.grid(row=2, column=0, sticky="ew", padx=25, pady=10)
        salida.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            salida,
            text="Resultado del ajuste",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"],
        ).pack(anchor="w", padx=20, pady=(18, 4))

        ctk.CTkLabel(
            salida,
            text="El polinomio minimiza la suma de los residuos al cuadrado.",
            font=FUENTES["pequena"],
            text_color=COLORES["texto_secundario"],
        ).pack(anchor="w", padx=20, pady=(0, 10))

        self.modelo_label = ctk.CTkLabel(
            salida,
            text="Calcula el ajuste para ver el modelo.",
            font=FUENTES["codigo"],
            text_color=COLORES["acento"],
            justify="left",
            anchor="w",
            wraplength=1050,
        )
        self.modelo_label.pack(fill="x", padx=20, pady=(0, 12))

        resumen = ctk.CTkFrame(salida, fg_color="transparent")
        resumen.pack(fill="x", padx=15, pady=(0, 10))
        resumen.grid_columnconfigure((0, 1, 2), weight=1, uniform="metricas")

        metricas = (
            ("grado", "Grado", COLORES["acento"]),
            ("r2", "R²", COLORES["exito"]),
            ("sce", "Suma de residuos²", COLORES["advertencia"]),
        )
        self.metricas = {}
        for columna, (clave, titulo, color) in enumerate(metricas):
            tarjeta, etiqueta = crear_tarjeta_resultado(
                resumen, titulo, "---", color
            )
            tarjeta.grid(
                row=0, column=columna, sticky="nsew", padx=5, pady=5
            )
            self.metricas[clave] = etiqueta

        ctk.CTkLabel(
            salida,
            text="Comparación por dato",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"],
        ).pack(anchor="w", padx=20, pady=(8, 6))

        tabla_frame, self.tabla_datos = crear_tabla(
            salida,
            ("xᵢ", "y observado", "y ajustado", "residuo"),
            altura=5,
        )
        tabla_frame.pack(fill="x", padx=20, pady=(0, 18))
        for columna in ("xᵢ", "y observado", "y ajustado", "residuo"):
            self.tabla_datos.column(columna, width=170, minwidth=110)

    def crear_grafica(self):
        grafica = crear_tarjeta(self)
        grafica.grid(row=3, column=0, sticky="nsew", padx=25, pady=(10, 25))

        ctk.CTkLabel(
            grafica,
            text="Gráfica del ajuste",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"],
        ).pack(anchor="w", padx=20, pady=(18, 5))

        self.panel = PanelGrafica(grafica)
        self.panel.pack(fill="both", expand=True, padx=20, pady=(0, 18))

    def cargar_ejemplo(self):
        """Rellena el formulario con un ejemplo de ajuste cuadrático."""
        datos = {
            self.x_entry: "0, 1, 2, 3, 4",
            self.y_entry: "1.2, 2.8, 5.1, 7.9, 11.2",
            self.degree_entry: "2",
        }
        for entrada, valor in datos.items():
            entrada.delete(0, "end")
            entrada.insert(0, valor)

    def calcular(self):
        try:
            xs = [
                float(valor.strip())
                for valor in self.x_entry.get().split(",")
                if valor.strip()
            ]
            ys = [
                float(valor.strip())
                for valor in self.y_entry.get().split(",")
                if valor.strip()
            ]
            grado = int(self.degree_entry.get())
            resultado = calcular_ajuste_curvas(xs, ys, grado)

            self.modelo_label.configure(
                text=(
                    f"P_{resultado['grado']}(x) = "
                    f"{resultado['polinomio_expandido']}"
                )
            )
            self.metricas["grado"].configure(text=str(resultado["grado"]))
            self.metricas["r2"].configure(
                text=(
                    "No definido"
                    if resultado["r2"] is None
                    else f"{resultado['r2']:.8g}"
                )
            )
            self.metricas["sce"].configure(
                text=f"{resultado['suma_cuadrados_error']:.8g}"
            )

            filas = [
                (
                    f"{xi:.8g}",
                    f"{yi:.8g}",
                    f"{ajustado:.8g}",
                    f"{residuo:.8g}",
                )
                for xi, yi, ajustado, residuo in zip(
                    resultado["nodos"],
                    resultado["valores"],
                    resultado["valores_ajustados"],
                    resultado["residuos"],
                )
            ]
            llenar_tabla(self.tabla_datos, filas)
            self.panel.mostrar(graficar_ajuste_curvas(resultado))
        except (ValueError, TypeError, ArithmeticError) as error:
            messagebox.showerror(
                "Error en los datos", str(error), parent=self.winfo_toplevel()
            )
