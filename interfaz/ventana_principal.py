import tkinter as tk

import customtkinter as ctk

from interfaz.estilos import (
    COLORES,
    FUENTES,
    ANCHO_VENTANA,
    ALTO_VENTANA,
    ANCHO_MENU,
    configurar_tema
)

from interfaz.componentes import (
    crear_encabezado,
    crear_tarjeta,
    crear_boton
)

from interfaz.vista_inicio import VistaInicio
from interfaz.vista_errores import VistaErrores
from interfaz.vista_binarios import VistaBinarios
from interfaz.vista_raices import VistaRaices
from interfaz.vista_taylor import VistaTaylor
from interfaz.vista_interpolacion import VistaInterpolacion
from interfaz.vista_ajuste_curvas import VistaAjusteCurvas

class VentanaPrincipal(ctk.CTk):

    def __init__(self):

        configurar_tema()

        super().__init__()

        # Configuración de la ventana
        self.title("SimuMath - Numerical Methods")

        self.geometry(
            f"{ANCHO_VENTANA}x{ALTO_VENTANA}"
        )

        self.minsize(950, 650)
        self.state("zoomed")

        self.configure(
            fg_color=COLORES["fondo"]
        )

        # Configuración de filas y columnas
        self.grid_rowconfigure(0, weight=1)

        self.grid_columnconfigure(1, weight=1)

        # Control de navegación
        self.botones_menu = {}

        self.vista_actual = None

        # Construir la interfaz
        self.crear_menu_lateral()

        self.crear_area_contenido()

        # Mostrar la pantalla inicial
        self.mostrar_vista("inicio")

    def destroy(self):
        """Evita borrar dos veces comandos Tcl al cerrar la ventana raíz."""
        comandos = self._tclCommands
        if comandos is not None:
            comandos_validos = []
            comandos_vistos = set()
            for nombre in comandos:
                if nombre in comandos_vistos:
                    continue
                comandos_vistos.add(nombre)
                try:
                    existe = self.tk.call("info", "commands", nombre)
                except tk.TclError:
                    continue
                if existe:
                    comandos_validos.append(nombre)
            self._tclCommands = comandos_validos
        super().destroy()


    def crear_menu_lateral(self):

        self.menu_lateral = ctk.CTkFrame(
            self,
            width=ANCHO_MENU,
            fg_color=COLORES["menu"],
            corner_radius=0
        )

        self.menu_lateral.grid(
            row=0,
            column=0,
            sticky="ns"
        )

        self.menu_lateral.grid_propagate(False)

        self.menu_lateral.grid_columnconfigure(
            0,
            weight=1
        )

        self.menu_lateral.grid_rowconfigure(
            10,
            weight=1
        )

        # Nombre de la aplicación
        ctk.CTkLabel(
            self.menu_lateral,
            text="SimuMath",
            font=("Segoe UI", 30, "bold"),
            text_color=COLORES["acento"]
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=25,
            pady=(30, 0)
        )

        ctk.CTkLabel(
            self.menu_lateral,
            text="Numerical Methods",
            font=FUENTES["pequena"],
            text_color=COLORES["menu_texto_secundario"]
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=25,
            pady=(0, 25)
        )

        ctk.CTkLabel(
            self.menu_lateral,
            text="MENÚ PRINCIPAL",
            font=("Segoe UI", 11, "bold"),
            text_color=COLORES["menu_texto_secundario"]
        ).grid(
            row=2,
            column=0,
            sticky="w",
            padx=25,
            pady=(10, 10)
        )

        # Opciones del menú
        opciones = [
            ("Inicio", "inicio"),
            ("Teoría del error", "errores"),
            ("Conversión binaria", "binarios"),
            ("Series de Taylor", "taylor"),
            ("Búsqueda de raíces", "raices"),
            ("Interpolación", "interpolacion"),
            ("Ajuste de curvas", "ajuste_curvas")
        ]

        for i, (texto, destino) in enumerate(
            opciones
        ):

            boton = ctk.CTkButton(
                self.menu_lateral,
                text=texto,
                anchor="w",
                height=45,
                corner_radius=8,
                font=FUENTES["normal"],
                fg_color="transparent",
                hover_color=COLORES["menu_hover"],
                text_color=COLORES["menu_text"],
                command=lambda d=destino: (
                    self.mostrar_vista(d)
                )
            )

            boton.grid(
                row=i + 3,
                column=0,
                sticky="ew",
                padx=15,
                pady=4
            )

            self.botones_menu[destino] = boton

        # Información inferior
        ctk.CTkLabel(
            self.menu_lateral,
            text="Universidad del Valle",
            font=FUENTES["pequena"],
            text_color=COLORES["menu_texto_secundario"]
        ).grid(
            row=11,
            column=0,
            pady=(10, 0)
        )

        ctk.CTkLabel(
            self.menu_lateral,
            text="SimuMath v1.0",
            font=FUENTES["pequena"],
            text_color=COLORES["menu_texto_secundario"]
        ).grid(
            row=12,
            column=0,
            pady=(0, 20)
        )


    def crear_area_contenido(self):

        self.area_contenido = ctk.CTkFrame(
            self,
            fg_color=COLORES["fondo"],
            corner_radius=0
        )

        self.area_contenido.grid(
            row=0,
            column=1,
            sticky="nsew"
        )


    def actualizar_menu(self, destino):

        for nombre, boton in self.botones_menu.items():

            if nombre == destino:

                boton.configure(
                    fg_color=COLORES["principal"]
                )

            else:

                boton.configure(
                    fg_color="transparent"
                )

    def mostrar_vista(self, destino):

        # Eliminar la vista anterior
        if self.vista_actual is not None:

            self.vista_actual.destroy()

        # Actualizar el botón seleccionado
        self.actualizar_menu(destino)

        # Pantalla de inicio
        if destino == "inicio":

            self.vista_actual = VistaInicio(
                self.area_contenido,
                self.mostrar_vista
            )

        # Teoría del error
        elif destino == "errores":

            self.vista_actual = VistaErrores(
                self.area_contenido
            )

        # Conversión binaria
        elif destino == "binarios":

            self.vista_actual = VistaBinarios(
                self.area_contenido
            )

        # Búsqueda de raíces
        elif destino == "raices":

            self.vista_actual = VistaRaices(
                self.area_contenido
            )

        # Series de Taylor
        elif destino == "taylor":

            self.vista_actual = VistaTaylor(
                self.area_contenido
            )

        # Interpolación
        elif destino == "interpolacion":

            self.vista_actual = VistaInterpolacion(
                self.area_contenido
            )

        elif destino == "ajuste_curvas":

            self.vista_actual = VistaAjusteCurvas(
                self.area_contenido
            )

        else:

            self.vista_actual = (
                self.crear_vista_temporal(destino)
            )

        # Mostrar la vista seleccionada
        self.vista_actual.pack(
            fill="both",
            expand=True
        )
    


    def crear_vista_temporal(self, destino):

        titulos = {
            "errores": "Teoría del error",
            "binarios": "Conversión binaria",
            "taylor": "Series de Taylor",
            "raices": "Búsqueda de raíces",
            "interpolacion": "Interpolación"
            ,"ajuste_curvas": "Ajuste de curvas"
        }

        frame = ctk.CTkFrame(
            self.area_contenido,
            fg_color=COLORES["fondo"]
        )

        encabezado = crear_encabezado(
            frame,
            titulos.get(destino, "Módulo"),
            "Simulación y Computación Numérica"
        )

        encabezado.pack(
            fill="x",
            padx=30,
            pady=30
        )

        tarjeta = crear_tarjeta(frame)

        tarjeta.pack(
            fill="x",
            padx=30,
            pady=15
        )

        ctk.CTkLabel(
            tarjeta,
            text="Módulo en construcción",
            font=FUENTES["subtitulo"],
            text_color=COLORES["acento"]
        ).pack(pady=(40, 10))

        ctk.CTkLabel(
            tarjeta,
            text=(
                "Próximamente integraremos los "
                "algoritmos matemáticos, formularios, "
                "tablas y gráficas."
            ),
            font=FUENTES["normal"],
            text_color=COLORES["menu_texto_secundario"],
            wraplength=500
        ).pack(pady=10)

        crear_boton(
            tarjeta,
            "Volver al inicio",
            lambda: self.mostrar_vista("inicio")
        ).pack(pady=(15, 40))

        return frame



