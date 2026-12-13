import customtkinter as ctk

from tkinter import messagebox

from interfaz.estilos import COLORES, FUENTES

from interfaz.componentes import (
    crear_encabezado,
    crear_tarjeta,
    crear_campo,
    crear_boton,
    crear_tabla,
    llenar_tabla,
    limpiar_tabla
)

from metodos.binarios import (
    decimal_a_binario,
    binario_a_decimal
)

from utilidades.validaciones import validar_entero


from interfaz.desplazamiento import Desplazable

class VistaBinarios(Desplazable):

    def __init__(self, padre):

        super().__init__(
            padre,
            fg_color=COLORES["fondo"],
            corner_radius=0
        )

        self.grid_columnconfigure(0, weight=1)

        self.modo = ctk.StringVar(
            value="Decimal a binario"
        )

        self.crear_encabezado_vista()
        self.crear_formulario()
        self.crear_resultado()
        self.crear_procedimiento()

        self.cambiar_modo()


    def crear_encabezado_vista(self):

        encabezado = crear_encabezado(
            self,
            "Conversión binaria",
            "Convierte números entre los sistemas "
            "decimal y binario paso a paso."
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

        tarjeta.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            tarjeta,
            text="Datos de entrada",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"]
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=20,
            pady=(20, 15)
        )

        # Selector del tipo de conversión
        selector = ctk.CTkSegmentedButton(
            tarjeta,
            values=[
                "Decimal a binario",
                "Binario a decimal"
            ],
            variable=self.modo,
            command=self.cambiar_modo,
            font=FUENTES["normal"],
            selected_color=COLORES["principal"],
            selected_hover_color=COLORES["principal_hover"],
            unselected_color=COLORES["entrada"],
            unselected_hover_color=COLORES["borde"]
        )

        selector.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=20,
            pady=10
        )

        # Etiqueta del número
        self.etiqueta_numero = ctk.CTkLabel(
            tarjeta,
            text="Número decimal",
            font=FUENTES["normal"],
            text_color=COLORES["texto"]
        )

        self.etiqueta_numero.grid(
            row=2,
            column=0,
            sticky="w",
            padx=20,
            pady=(10, 5)
        )

        # Entrada del número
        self.entrada_numero = ctk.CTkEntry(
            tarjeta,
            height=40,
            font=FUENTES["normal"],
            fg_color=COLORES["entrada"],
            border_color=COLORES["borde"],
            text_color=COLORES["texto"]
        )

        self.entrada_numero.grid(
            row=3,
            column=0,
            sticky="ew",
            padx=20,
            pady=(0, 10)
        )

        # Campo de precisión
        self.frame_precision, self.entrada_precision = (
            crear_campo(
                tarjeta,
                "Precisión fraccionaria (bits)",
                valor_inicial="10"
            )
        )

        self.frame_precision.grid(
            row=4,
            column=0,
            sticky="ew",
            padx=20,
            pady=10
        )

        # Botones
        botones = ctk.CTkFrame(
            tarjeta,
            fg_color="transparent"
        )

        botones.grid(
            row=5,
            column=0,
            sticky="ew",
            padx=20,
            pady=20
        )

        crear_boton(
            botones,
            "Convertir número",
            self.convertir,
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


    def crear_resultado(self):

        tarjeta = crear_tarjeta(self)

        tarjeta.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=25,
            pady=10
        )

        ctk.CTkLabel(
            tarjeta,
            text="Resultado de la conversión",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"]
        ).pack(
            pady=(20, 10)
        )

        self.etiqueta_resultado = ctk.CTkLabel(
            tarjeta,
            text="---",
            font=FUENTES["resultado"],
            text_color=COLORES["acento"],
            wraplength=650
        )

        self.etiqueta_resultado.pack(
            padx=20,
            pady=10
        )

        self.etiqueta_equivalencia = ctk.CTkLabel(
            tarjeta,
            text="",
            font=FUENTES["normal"],
            text_color=COLORES["texto"],
            wraplength=650
        )

        self.etiqueta_equivalencia.pack(
            padx=20,
            pady=5
        )

        self.etiqueta_estado = ctk.CTkLabel(
            tarjeta,
            text="",
            font=FUENTES["pequena"],
            text_color=COLORES["exito"]
        )

        self.etiqueta_estado.pack(
            pady=(5, 20)
        )


    def crear_procedimiento(self):

        self.tarjeta_procedimiento = crear_tarjeta(self)

        self.tarjeta_procedimiento.grid(
            row=3,
            column=0,
            sticky="ew",
            padx=25,
            pady=(10, 25)
        )

        ctk.CTkLabel(
            self.tarjeta_procedimiento,
            text="Procedimiento matemático",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"]
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        # Procedimiento decimal a binario
        self.frame_decimal = ctk.CTkFrame(
            self.tarjeta_procedimiento,
            fg_color="transparent"
        )

        ctk.CTkLabel(
            self.frame_decimal,
            text="1. Conversión de la parte entera",
            font=FUENTES["encabezado"],
            text_color=COLORES["acento"]
        ).pack(
            anchor="w",
            pady=10
        )

        contenedor, self.tabla_entera = crear_tabla(
            self.frame_decimal,
            (
                "Dividendo",
                "Divisor",
                "Cociente",
                "Residuo"
            ),
            altura=6
        )

        contenedor.pack(
            fill="both",
            expand=True
        )

        ctk.CTkLabel(
            self.frame_decimal,
            text="Los residuos se leen de abajo hacia arriba.",
            font=FUENTES["pequena"],
            text_color=COLORES["texto_secundario"],
            wraplength=650
        ).pack(
            anchor="w",
            pady=10
        )

        ctk.CTkLabel(
            self.frame_decimal,
            text="2. Conversión de la parte fraccionaria",
            font=FUENTES["encabezado"],
            text_color=COLORES["acento"]
        ).pack(
            anchor="w",
            pady=10
        )

        contenedor, self.tabla_fraccion = crear_tabla(
            self.frame_decimal,
            (
                "Iteración",
                "Fracción",
                "Producto x 2",
                "Bit",
                "Nueva fracción"
            ),
            altura=6
        )

        contenedor.pack(
            fill="both",
            expand=True
        )

        ctk.CTkLabel(
            self.frame_decimal,
            text="Los bits se leen de arriba hacia abajo.",
            font=FUENTES["pequena"],
            text_color=COLORES["texto_secundario"]
        ).pack(
            anchor="w",
            pady=10
        )

        # Procedimiento binario a decimal
        self.frame_binario = ctk.CTkFrame(
            self.tarjeta_procedimiento,
            fg_color="transparent"
        )

        ctk.CTkLabel(
            self.frame_binario,
            text="Descomposición en potencias de dos",
            font=FUENTES["encabezado"],
            text_color=COLORES["acento"]
        ).pack(
            anchor="w",
            pady=10
        )

        contenedor, self.tabla_binaria = crear_tabla(
            self.frame_binario,
            (
                "Bit",
                "Exponente",
                "Operación",
                "Valor"
            ),
            altura=8
        )

        contenedor.pack(
            fill="both",
            expand=True
        )

        # Explicación final
        self.texto_procedimiento = ctk.CTkTextbox(
            self.tarjeta_procedimiento,
            height=180,
            font=FUENTES["codigo"],
            fg_color=COLORES["entrada"],
            text_color=COLORES["texto"],
            corner_radius=8,
            wrap="word"
        )

        self.texto_procedimiento.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        self.mostrar_texto(
            "Ingresa un número para visualizar "
            "el procedimiento."
        )


    def cambiar_modo(self, valor=None):

        self.limpiar()

        self.frame_decimal.pack_forget()
        self.frame_binario.pack_forget()

        if self.modo.get() == "Decimal a binario":

            self.etiqueta_numero.configure(
                text="Número decimal"
            )

            self.entrada_numero.configure(
                placeholder_text="Ej. 10.625"
            )

            self.frame_precision.grid()

            self.frame_decimal.pack(
                fill="both",
                expand=True,
                padx=20,
                pady=10,
                before=self.texto_procedimiento
            )

        else:

            self.etiqueta_numero.configure(
                text="Número binario"
            )

            self.entrada_numero.configure(
                placeholder_text="Ej. 1010.101"
            )

            self.frame_precision.grid_remove()

            self.frame_binario.pack(
                fill="both",
                expand=True,
                padx=20,
                pady=10,
                before=self.texto_procedimiento
            )


    def convertir(self):

        try:

            numero = self.entrada_numero.get().strip()

            if not numero:

                raise ValueError(
                    "Debes ingresar un número."
                )

            self.reiniciar_resultados()

            if self.modo.get() == "Decimal a binario":

                precision = validar_entero(
                    self.entrada_precision.get(),
                    "Precisión",
                    minimo=1
                )

                if precision > 64:

                    raise ValueError(
                        "La precisión máxima es de 64 bits."
                    )

                resultado = decimal_a_binario(
                    numero,
                    precision
                )

                self.mostrar_decimal_binario(resultado)

            else:

                resultado = binario_a_decimal(numero)

                self.mostrar_binario_decimal(resultado)

        except (ValueError, ArithmeticError) as error:

            self.reiniciar_resultados()

            self.mostrar_texto(
                "No fue posible realizar la conversión."
            )

            messagebox.showerror(
                "Error en los datos",
                str(error),
                parent=self.winfo_toplevel()
            )


    def mostrar_decimal_binario(self, resultado):

        decimal = resultado["decimal"]
        binario = resultado["binario"]

        exacta = resultado["conversion_exacta"]

        self.etiqueta_resultado.configure(
            text=binario
        )

        simbolo = "=" if exacta else "≈"

        self.etiqueta_equivalencia.configure(
            text=f"({decimal})₁₀ {simbolo} ({binario})₂"
        )

        if exacta:

            self.etiqueta_estado.configure(
                text="Conversión exacta",
                text_color=COLORES["exito"]
            )

        else:

            self.etiqueta_estado.configure(
                text="Conversión aproximada",
                text_color=COLORES["advertencia"]
            )

        # Llenar tabla de la parte entera
        filas_enteras = []

        for paso in resultado["pasos_entero"]:

            filas_enteras.append((
                paso["dividendo"],
                paso["divisor"],
                paso["cociente"],
                paso["residuo"]
            ))

        llenar_tabla(
            self.tabla_entera,
            filas_enteras
        )

        # Llenar tabla de la parte fraccionaria
        filas_fraccion = []

        for paso in resultado["pasos_fraccion"]:

            filas_fraccion.append((
                paso["iteracion"],
                self.formatear(paso["fraccion"]),
                self.formatear(paso["producto"]),
                paso["bit"],
                self.formatear(paso["nueva_fraccion"])
            ))

        llenar_tabla(
            self.tabla_fraccion,
            filas_fraccion
        )

        texto = (
            "CONVERSIÓN DECIMAL A BINARIO\n"
            "-----------------------------------\n"
            f"Número decimal: {decimal}\n\n"
            "1. Dividir la parte entera entre 2.\n"
            "2. Leer los residuos en orden inverso.\n"
            "3. Multiplicar la fracción por 2.\n"
            "4. Tomar la parte entera de cada producto.\n"
            "5. Unir las dos partes binarias.\n\n"
            f"Resultado: {binario}\n"
        )

        if not exacta:

            texto += (
                "\nSe alcanzó el límite de precisión "
                "fraccionaria solicitado.\n"
            )

        self.mostrar_texto(texto)


    def mostrar_binario_decimal(self, resultado):

        binario = resultado["binario"]
        decimal = resultado["decimal"]

        self.etiqueta_resultado.configure(
            text=self.formatear(decimal)
        )

        self.etiqueta_equivalencia.configure(
            text=(
                f"({binario})₂ = "
                f"({self.formatear(decimal)})₁₀"
            )
        )

        self.etiqueta_estado.configure(
            text="Conversión completada",
            text_color=COLORES["exito"]
        )

        filas = []
        operaciones = []

        for paso in resultado["pasos"]:

            bit = paso["bit"]
            exponente = paso["exponente"]
            valor = paso["valor"]

            operacion = f"{bit} x 2^({exponente})"

            filas.append((
                bit,
                exponente,
                operacion,
                self.formatear(valor)
            ))

            operaciones.append(
                self.formatear(valor)
            )

        llenar_tabla(
            self.tabla_binaria,
            filas
        )

        suma = " + ".join(operaciones)

        texto = (
            "CONVERSIÓN BINARIO A DECIMAL\n"
            "-----------------------------------\n"
            f"Número binario: {binario}\n\n"
            "Multiplicar cada bit por la potencia "
            "de dos correspondiente.\n\n"
            f"Suma de aportes:\n{suma}\n\n"
        )

        if str(binario).startswith("-"):

            texto += (
                "Se aplica el signo negativo "
                "al resultado de la suma.\n\n"
            )

        texto += (
            f"Resultado decimal: "
            f"{self.formatear(decimal)}"
        )

        self.mostrar_texto(texto)


    def formatear(self, valor):

        return f"{valor:.12g}"


    def mostrar_texto(self, texto):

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


    def reiniciar_resultados(self):

        self.etiqueta_resultado.configure(
            text="---"
        )

        self.etiqueta_equivalencia.configure(
            text=""
        )

        self.etiqueta_estado.configure(
            text=""
        )

        limpiar_tabla(self.tabla_entera)
        limpiar_tabla(self.tabla_fraccion)
        limpiar_tabla(self.tabla_binaria)


    def limpiar(self):

        self.entrada_numero.delete(
            0,
            "end"
        )

        self.entrada_precision.delete(
            0,
            "end"
        )

        self.entrada_precision.insert(
            0,
            "10"
        )

        self.reiniciar_resultados()

        self.mostrar_texto(
            "Ingresa un número y presiona "
            "'Convertir número'."
        )


    def cargar_ejemplo(self):

        self.limpiar()

        if self.modo.get() == "Decimal a binario":

            self.entrada_numero.insert(
                0,
                "10.625"
            )

        else:

            self.entrada_numero.insert(
                0,
                "1010.101"
            )
