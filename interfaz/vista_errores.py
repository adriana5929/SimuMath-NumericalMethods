import customtkinter as ctk

from tkinter import messagebox

from interfaz.estilos import (
    COLORES,
    FUENTES
)

from interfaz.componentes import (
    crear_encabezado,
    crear_tarjeta,
    crear_campo,
    crear_boton,
    crear_tarjeta_resultado
)

from metodos.errores import calcular_errores


from interfaz.desplazamiento import Desplazable

class VistaErrores(Desplazable):

    def __init__(self, padre):

        super().__init__(
            padre,
            fg_color=COLORES["fondo"],
            corner_radius=0
        )

        self.grid_columnconfigure(
            0,
            weight=1
        )

        self.crear_encabezado_vista()

        self.crear_formulario()

        self.crear_resultados()

        self.crear_procedimiento()


    def crear_encabezado_vista(self):

        encabezado = crear_encabezado(
            self,
            "Teoría del error",
            "Calcula y analiza los errores "
            "de aproximación numérica."
        )

        encabezado.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=25,
            pady=(25, 15)
        )
    def crear_formulario(self):

        tarjeta = crear_tarjeta(self)

        tarjeta.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=25,
            pady=10
        )

        tarjeta.grid_columnconfigure(
            (0, 1),
            weight=1,
            uniform="campos"
        )

        ctk.CTkLabel(
            tarjeta,
            text="Datos de entrada",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"]
        ).grid(
            row=0,
            column=0,
            columnspan=2,
            sticky="w",
            padx=20,
            pady=(20, 15)
        )

        # Campo del valor exacto
        frame_exacto, self.entrada_exacto = (
            crear_campo(
                tarjeta,
                "Valor exacto",
                placeholder="Ej. 3.14159265"
            )
        )

        frame_exacto.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=20,
            pady=10
        )

        # Campo del valor aproximado
        frame_aproximado, self.entrada_aproximado = (
            crear_campo(
                tarjeta,
                "Valor aproximado",
                placeholder="Ej. 3.14"
            )
        )

        frame_aproximado.grid(
            row=1,
            column=1,
            sticky="ew",
            padx=20,
            pady=10
        )

        # Contenedor de botones
        botones = ctk.CTkFrame(
            tarjeta,
            fg_color="transparent"
        )

        botones.grid(
            row=2,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=20,
            pady=20
        )

        crear_boton(
            botones,
            "Calcular errores",
            self.calcular,
            ancho=180
        ).pack(
            side="left",
            padx=(0, 10)
        )

        ctk.CTkButton(
            botones,
            text="Limpiar",
            command=self.limpiar,
            height=42,
            font=FUENTES["boton"],
            fg_color="transparent",
            border_width=1,
            border_color=COLORES["borde"],
            hover_color=COLORES["entrada"]
        ).pack(
            side="left",
            padx=5
        )

        ctk.CTkButton(
            botones,
            text="Cargar ejemplo",
            command=self.cargar_ejemplo,
            height=42,
            font=FUENTES["boton"],
            fg_color="transparent",
            border_width=1,
            border_color=COLORES["borde"],
            hover_color=COLORES["entrada"]
        ).pack(
            side="left",
            padx=5
        )
    def crear_resultados(self):

        contenedor = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        contenedor.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=20,
            pady=10
        )

        contenedor.grid_columnconfigure(
            (0, 1, 2),
            weight=1,
            uniform="resultados"
        )

        # Error absoluto
        tarjeta, self.resultado_absoluto = (
            crear_tarjeta_resultado(
                contenedor,
                "Error absoluto",
                "---",
                COLORES["acento"]
            )
        )

        tarjeta.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=5
        )

        # Error relativo
        tarjeta, self.resultado_relativo = (
            crear_tarjeta_resultado(
                contenedor,
                "Error relativo",
                "---",
                COLORES["exito"]
            )
        )

        tarjeta.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=5
        )

        # Error porcentual
        tarjeta, self.resultado_porcentual = (
            crear_tarjeta_resultado(
                contenedor,
                "Error porcentual",
                "---",
                COLORES["advertencia"]
            )
        )

        tarjeta.grid(
            row=0,
            column=2,
            sticky="nsew",
            padx=5
        )
    def crear_procedimiento(self):

        tarjeta = crear_tarjeta(self)

        tarjeta.grid(
            row=3,
            column=0,
            sticky="ew",
            padx=25,
            pady=(10, 25)
        )

        ctk.CTkLabel(
            tarjeta,
            text="Procedimiento matemático",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"]
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        self.texto_procedimiento = ctk.CTkTextbox(
            tarjeta,
            height=330,
            corner_radius=8,
            font=FUENTES["codigo"],
            fg_color=COLORES["entrada"],
            text_color=COLORES["texto"],
            border_width=1,
            border_color=COLORES["borde"],
            wrap="word"
        )

        self.texto_procedimiento.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

        self.mostrar_procedimiento(
            "Ingresa los valores y presiona "
            "'Calcular errores' para visualizar "
            "el procedimiento."
        )


    def mostrar_procedimiento(self, texto):

        self.texto_procedimiento.configure(
            state="normal"
        )

        self.texto_procedimiento.delete(
            "1.0",
            "end"
        )

        self.texto_procedimiento.insert(
            "1.0",
            texto
        )

        self.texto_procedimiento.configure(
            state="disabled"
        )
    def calcular(self):

        try:

            # Recuperar los datos ingresados
            valor_exacto = self.entrada_exacto.get()

            valor_aproximado = (
                self.entrada_aproximado.get()
            )

            # Ejecutar el algoritmo matemático
            resultado = calcular_errores(
                valor_exacto,
                valor_aproximado
            )

            # Recuperar los resultados
            absoluto = resultado["error_absoluto"]

            relativo = resultado["error_relativo"]

            porcentual = resultado[
                "error_porcentual"
            ]

            # Actualizar error absoluto
            self.resultado_absoluto.configure(
                text=self.formatear_numero(absoluto)
            )

            # Actualizar error relativo
            self.resultado_relativo.configure(
                text=self.formatear_numero(relativo)
            )

            # Actualizar error porcentual
            if porcentual is None:

                texto_porcentual = "Indefinido"

            else:

                texto_porcentual = (
                    self.formatear_numero(porcentual)
                    + "%"
                )

            self.resultado_porcentual.configure(
                text=texto_porcentual
            )

            # Generar procedimiento matemático
            self.generar_procedimiento(resultado)

        except (ValueError, ArithmeticError) as error:

            self.reiniciar_resultados()

            self.mostrar_procedimiento(
                "No fue posible realizar el cálculo. "
                "Verifica los datos ingresados."
            )

            messagebox.showerror(
                "Error en los datos",
                str(error),
                parent=self.winfo_toplevel()
            )


    def formatear_numero(self, valor):

        if valor is None:

            return "Indefinido"

        return f"{valor:.8g}"
    def generar_procedimiento(self, resultado):

        exacto = resultado["valor_exacto"]

        aproximado = resultado[
            "valor_aproximado"
        ]

        absoluto = resultado["error_absoluto"]

        relativo = resultado["error_relativo"]

        porcentual = resultado[
            "error_porcentual"
        ]

        texto = (
            "DATOS DEL EJERCICIO\n"
            "----------------------------------------\n"
            f"Valor exacto: {exacto:.12g}\n"
            f"Valor aproximado: {aproximado:.12g}\n\n"

            "1. ERROR ABSOLUTO\n"
            "----------------------------------------\n"
            "Ea = |Ve - Va|\n"
            f"Ea = |{exacto:.12g} - "
            f"({aproximado:.12g})|\n"
            f"Ea = {absoluto:.12g}\n\n"

            "2. ERROR RELATIVO\n"
            "----------------------------------------\n"
            "Er = Ea / |Ve|\n"
        )

        if relativo is not None:

            texto += (
                f"Er = {absoluto:.12g} / "
                f"|{exacto:.12g}|\n"
                f"Er = {relativo:.12g}\n\n"
            )

        else:

            texto += (
                "El valor exacto es cero.\n"
                "No se puede dividir entre cero.\n"
                "Error relativo: Indefinido.\n\n"
            )

        texto += (
            "3. ERROR PORCENTUAL\n"
            "----------------------------------------\n"
            "Ep = Er * 100\n"
        )

        if porcentual is not None:

            texto += (
                f"Ep = {relativo:.12g} * 100\n"
                f"Ep = {porcentual:.12g}%\n\n"
            )

        else:

            texto += (
                "El error porcentual es indefinido "
                "porque el error relativo no existe.\n\n"
            )

        texto += (
            "INTERPRETACIÓN DEL RESULTADO\n"
            "----------------------------------------\n"
            "El error absoluto representa la distancia "
            "entre el valor exacto y el aproximado.\n"
        )

        if porcentual is not None:

            texto += (
                f"La diferencia representa el "
                f"{porcentual:.8g}% de la magnitud "
                "del valor exacto.\n"
            )

        self.mostrar_procedimiento(texto)

    def reiniciar_resultados(self):

        self.resultado_absoluto.configure(
            text="---"
        )

        self.resultado_relativo.configure(
            text="---"
        )

        self.resultado_porcentual.configure(
            text="---"
        )


    def limpiar(self):

        self.entrada_exacto.delete(
            0,
            "end"
        )

        self.entrada_aproximado.delete(
            0,
            "end"
        )

        self.reiniciar_resultados()

        self.mostrar_procedimiento(
            "Ingresa los valores y presiona "
            "'Calcular errores' para visualizar "
            "el procedimiento."
        )

        self.entrada_exacto.focus_set()


    def cargar_ejemplo(self):

        self.limpiar()

        self.entrada_exacto.insert(
            0,
            "3.14159265"
        )

        self.entrada_aproximado.insert(
            0,
            "3.14"
        )


