import customtkinter as ctk

from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg,
    NavigationToolbar2Tk
)

from interfaz.estilos import COLORES


class PanelGrafica(ctk.CTkFrame):

    def __init__(self, padre):

        super().__init__(
            padre,
            fg_color=COLORES["tarjeta"],
            corner_radius=8
        )

        self.canvas = None
        self.toolbar = None
        self.figura = None


    def mostrar(self, figura):

        # Mantener el canvas y la barra evita reconstruir widgets al cambiar
        # de iteración en la vista de raíces.
        if self.canvas is not None:
            if self.figura is not None:
                self.figura.clear()
            self.figura = figura
            self.canvas.figure = figura
            figura.set_canvas(self.canvas)
            if self.toolbar is not None:
                self.toolbar.update()
            self.canvas.draw_idle()
            return

        self.figura = figura

        # Integrar Matplotlib con Tkinter
        self.canvas = FigureCanvasTkAgg(
            figura,
            master=self
        )

        self.canvas.draw()

        # Barra de herramientas
        self.toolbar = NavigationToolbar2Tk(
            self.canvas,
            self,
            pack_toolbar=False
        )

        self.toolbar.update()

        self.toolbar.pack(
            side="bottom",
            fill="x"
        )

        # Mostrar la gráfica
        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=True,
            padx=5,
            pady=5
        )


    def limpiar(self):

        # Figure.clear actualiza el historial de la barra de navegación.
        # Debe ejecutarse mientras la barra todavía existe.
        if self.figura is not None:
            self.figura.clear()
            self.figura = None

        if self.toolbar is not None:
            self.toolbar.destroy()
            self.toolbar = None

        if self.canvas is not None:
            self.canvas.get_tk_widget().destroy()
            self.canvas = None


