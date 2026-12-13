import customtkinter as ctk

from interfaz.estilos import (
    COLORES,
    FUENTES
)

from interfaz.componentes import (
    crear_tarjeta,
    crear_boton
)


from interfaz.desplazamiento import Desplazable

class VistaInicio(Desplazable):

    def __init__(self, padre, navegar):

        super().__init__(
            padre,
            fg_color=COLORES["fondo"],
            corner_radius=0
        )

        self.navegar = navegar

        self.grid_columnconfigure(0, weight=1)

        self.crear_bienvenida()

        self.crear_estadisticas()

        self.crear_modulos()

        self.crear_pie_pagina()


    def crear_bienvenida(self):

        bienvenida = ctk.CTkFrame(
            self,
            fg_color=COLORES["menu"],
            corner_radius=15
        )

        bienvenida.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=25,
            pady=(25, 15)
        )

        ctk.CTkLabel(
            bienvenida,
            text="Bienvenido a SimuMath",
            font=FUENTES["titulo"],
            text_color=COLORES["menu_text"]
        ).pack(
            anchor="w",
            padx=25,
            pady=(25, 5)
        )

        ctk.CTkLabel(
            bienvenida,
            text="Simulación y Computación Numérica",
            font=FUENTES["encabezado"],
            text_color=COLORES["acento"]
        ).pack(
            anchor="w",
            padx=25
        )

        ctk.CTkLabel(
            bienvenida,
            text=(
                "Explora, calcula y visualiza métodos "
                "numéricos mediante herramientas "
                "interactivas, procedimientos paso a paso "
                "y representaciones gráficas."
            ),
            font=FUENTES["normal"],
            text_color=COLORES["menu_texto_secundario"],
            wraplength=650,
            justify="left"
        ).pack(
            anchor="w",
            padx=25,
            pady=(15, 25)
        )


    def crear_estadisticas(self):

        contenedor = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        contenedor.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=25,
            pady=10
        )

        contenedor.grid_columnconfigure(
            (0, 1, 2),
            weight=1,
            uniform="estadisticas"
        )

        estadisticas = [
            ("9", "Herramientas de cálculo"),
            ("5", "Módulos principales"),
            ("4", "Métodos de raíces")
        ]

        for i, (valor, titulo) in enumerate(
            estadisticas
        ):

            tarjeta = crear_tarjeta(contenedor)

            tarjeta.grid(
                row=0,
                column=i,
                sticky="nsew",
                padx=5
            )

            ctk.CTkLabel(
                tarjeta,
                text=valor,
                font=FUENTES["titulo"],
                text_color=COLORES["acento"]
            ).pack(pady=(15, 0))

            ctk.CTkLabel(
                tarjeta,
                text=titulo,
                font=FUENTES["pequena"],
                text_color=COLORES["texto_secundario"]
            ).pack(pady=(5, 15))


    def crear_modulos(self):

        ctk.CTkLabel(
            self,
            text="Explorar módulos",
            font=FUENTES["subtitulo"],
            text_color=COLORES["texto"]
        ).grid(
            row=2,
            column=0,
            sticky="w",
            padx=30,
            pady=(20, 10)
        )

        contenedor = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        contenedor.grid(
            row=3,
            column=0,
            sticky="ew",
            padx=25
        )

        contenedor.grid_columnconfigure(
            (0, 1),
            weight=1,
            uniform="modulos"
        )

        modulos = [
            (
                "01",
                "Teoría del error",
                "Calcula errores absolutos, relativos "
                "y porcentuales.",
                "errores"
            ),
            (
                "02",
                "Conversión binaria",
                "Convierte números decimales y binarios "
                "mostrando el procedimiento.",
                "binarios"
            ),
            (
                "03",
                "Series de Taylor",
                "Construye polinomios de Taylor y "
                "analiza el error de aproximación.",
                "taylor"
            ),
            (
                "04",
                "Búsqueda de raíces",
                "Resuelve ecuaciones con bisección, "
                "Newton-Raphson, secante y falsa posición.",
                "raices"
            ),
            (
                "05",
                "Interpolación",
                "Construye polinomios mediante Lagrange "
                "y diferencias divididas de Newton.",
                "interpolacion"
            )
        ]

        for i, modulo in enumerate(modulos):

            numero, titulo, descripcion, destino = modulo

            tarjeta = crear_tarjeta(contenedor)

            tarjeta.grid(
                row=i // 2,
                column=i % 2,
                sticky="nsew",
                padx=5,
                pady=5
            )

            ctk.CTkLabel(
                tarjeta,
                text=numero,
                font=FUENTES["subtitulo"],
                text_color=COLORES["acento"]
            ).pack(
                anchor="w",
                padx=20,
                pady=(15, 5)
            )

            ctk.CTkLabel(
                tarjeta,
                text=titulo,
                font=FUENTES["encabezado"],
                text_color=COLORES["texto"]
            ).pack(
                anchor="w",
                padx=20
            )

            ctk.CTkLabel(
                tarjeta,
                text=descripcion,
                font=FUENTES["pequena"],
                text_color=COLORES["texto_secundario"],
                wraplength=300,
                justify="left"
            ).pack(
                anchor="w",
                padx=20,
                pady=10
            )

            boton = crear_boton(
                tarjeta,
                "Abrir módulo",
                lambda d=destino: self.navegar(d)
            )

            boton.pack(
                anchor="w",
                padx=20,
                pady=(0, 20)
            )


    def crear_pie_pagina(self):

        ctk.CTkLabel(
            self,
            text=(
                "Universidad del Valle | Ingeniería de Sistemas\n"
                "Proyecto de Simulación y Computación Numérica"
            ),
            font=FUENTES["pequena"],
            text_color=COLORES["texto_secundario"],
            justify="center"
        ).grid(
            row=4,
            column=0,
            pady=25
        )





