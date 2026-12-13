import customtkinter as ctk
from tkinter import messagebox

from interfaz.estilos import COLORES, FUENTES
from interfaz.componentes import crear_encabezado, crear_tarjeta, crear_campo, crear_boton
from interfaz.componentes_graficos import PanelGrafica
from metodos.ajuste_curvas import calcular_ajuste_curvas
from utilidades.graficas import graficar_ajuste_curvas


from interfaz.desplazamiento import Desplazable

class VistaAjusteCurvas(Desplazable):
    """Interfaz para ajustar una curva a datos tabulados."""
    def __init__(self, padre):
        super().__init__(padre, fg_color=COLORES["fondo"], corner_radius=0)
        self.grid_columnconfigure(0, weight=1)
        encabezado = crear_encabezado(self, "Ajuste de curvas",
            "Ajusta un polinomio a datos tabulados mediante mínimos cuadrados.")
        encabezado.grid(row=0, column=0, sticky="ew", padx=25, pady=(25, 15))

        form = crear_tarjeta(self)
        form.grid(row=1, column=0, sticky="ew", padx=25, pady=10)
        form.grid_columnconfigure((0, 1), weight=1, uniform="campos")
        _, self.x_entry = crear_campo(form, "Valores x, separados por coma", "Ej. 0, 1, 2, 3")
        self.x_entry.master.grid(row=0, column=0, sticky="ew", padx=20, pady=15)
        _, self.y_entry = crear_campo(form, "Valores y, separados por coma", "Ej. 1, 2.1, 2.9, 4.2")
        self.y_entry.master.grid(row=0, column=1, sticky="ew", padx=20, pady=15)
        _, self.degree_entry = crear_campo(form, "Grado del polinomio", valor_inicial="1")
        self.degree_entry.master.grid(row=1, column=0, sticky="ew", padx=20, pady=10)
        botones = ctk.CTkFrame(form, fg_color="transparent")
        botones.grid(row=1, column=1, sticky="w", padx=20, pady=10)
        crear_boton(botones, "Calcular ajuste", self.calcular, 180).pack(side="left", padx=(0, 8))
        crear_boton(botones, "Cargar ejemplo", self.cargar_ejemplo, 150).pack(side="left")

        out = crear_tarjeta(self)
        out.grid(row=2, column=0, sticky="ew", padx=25, pady=10)
        self.resultado_label = ctk.CTkLabel(out, text="Ingresa los datos para calcular el ajuste.",
            font=FUENTES["normal"], text_color=COLORES["texto"], justify="left", wraplength=800)
        self.resultado_label.pack(anchor="w", padx=20, pady=20)
        graph = crear_tarjeta(self)
        graph.grid(row=3, column=0, sticky="nsew", padx=25, pady=(10, 25))
        self.panel = PanelGrafica(graph)
        self.panel.pack(fill="both", expand=True, padx=20, pady=20)

    def cargar_ejemplo(self):
        """Rellena el formulario con datos para un ajuste cuadrático."""
        ejemplos = {self.x_entry: "0, 1, 2, 3, 4", self.y_entry: "1.2, 2.8, 5.1, 7.9, 11.2", self.degree_entry: "2"}
        for entrada, valor in ejemplos.items():
            entrada.delete(0, "end")
            entrada.insert(0, valor)

    def calcular(self):
        try:
            xs = [float(v.strip()) for v in self.x_entry.get().split(",") if v.strip()]
            ys = [float(v.strip()) for v in self.y_entry.get().split(",") if v.strip()]
            degree = int(self.degree_entry.get())
            result = calcular_ajuste_curvas(xs, ys, degree)
            r2 = "No definido" if result["r2"] is None else f"{result['r2']:.10g}"
            txt = (f"Polinomio ajustado\nP(x) = {result['polinomio_expandido']}\n\n"
                   f"Coeficientes (potencias ascendentes): {result['coeficientes']}\n"
                   f"Suma de cuadrados de residuos: {result['suma_cuadrados_error']:.10g}\n"
                   f"Coeficiente de determinación R²: {r2}\n\n"
                   "Datos: x | y observado | y ajustado | residuo\n" +
                   "\n".join(f"{x:g} | {y:g} | {yp:.10g} | {r:.10g}"
                             for x, y, yp, r in zip(result["nodos"], result["valores"], result["valores_ajustados"], result["residuos"])))
            self.resultado_label.configure(text=txt)
            self.panel.mostrar(graficar_ajuste_curvas(result))
        except (ValueError, TypeError, ArithmeticError) as error:
            messagebox.showerror("Error en los datos", str(error), parent=self.winfo_toplevel())




