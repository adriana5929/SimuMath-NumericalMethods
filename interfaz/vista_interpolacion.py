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
    limpiar_tabla,
    mostrar_procedimiento
)

from interfaz.componentes_graficos import PanelGrafica

from metodos.lagrange import calcular_lagrange

from metodos.diferencias_divididas import (
    calcular_diferencias_divididas
)

from utilidades.graficas import graficar_interpolacion

from utilidades.validaciones import (
    validar_numero,
    validar_entero
)


from interfaz.desplazamiento import Desplazable

class VistaInterpolacion(Desplazable):

    def __init__(self, padre):

        super().__init__(
            padre,
            fg_color=COLORES["fondo"],
            corner_radius=0
        )

        self.grid_columnconfigure(0, weight=1)

        self.metodo = ctk.StringVar(
            value="Lagrange"
        )

        self.modo = ctk.StringVar(
            value="Función conocida"
        )

        self.resultado = None

        self.entradas_x = []
        self.entradas_y = []

        self.crear_encabezado_vista()
        self.crear_formulario()
        self.crear_polinomio()
        self.crear_resultados()
        self.crear_procedimiento()
        self.crear_grafica()

        self.generar_nodos()
        self.configurar_tabla()
        self.cambiar_modo()


    def crear_encabezado_vista(self):

        encabezado = crear_encabezado(
            self,
            "Interpolación polinómica",
            "Construye polinomios de interpolación "
            "y aproxima valores mediante Lagrange "
            "y diferencias divididas de Newton."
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
            text="Método de interpolación",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"]
        ).grid(
            row=0,
            column=0,
            columnspan=2,
            sticky="w",
            padx=20,
            pady=(20, 10)
        )

        selector_metodo = ctk.CTkSegmentedButton(
            tarjeta,
            values=[
                "Lagrange",
                "Diferencias divididas"
            ],
            variable=self.metodo,
            command=self.cambiar_metodo,
            font=FUENTES["normal"],
            selected_color=COLORES["principal"],
            selected_hover_color=COLORES["principal_hover"]
        )

        selector_metodo.grid(
            row=1,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=20,
            pady=10
        )

        ctk.CTkLabel(
            tarjeta,
            text="Modalidad de entrada",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"]
        ).grid(
            row=2,
            column=0,
            columnspan=2,
            sticky="w",
            padx=20,
            pady=(15, 5)
        )

        selector_modo = ctk.CTkSegmentedButton(
            tarjeta,
            values=[
                "Función conocida",
                "Tabla de datos"
            ],
            variable=self.modo,
            command=self.cambiar_modo,
            font=FUENTES["normal"],
            selected_color=COLORES["principal"],
            selected_hover_color=COLORES["principal_hover"]
        )

        selector_modo.grid(
            row=3,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=20,
            pady=10
        )

        # Campo de función matemática
        self.frame_funcion, self.entrada_funcion = (
            crear_campo(
                tarjeta,
                "Función f(x)",
                placeholder="Ej. cos(x)"
            )
        )

        self.frame_funcion.grid(
            row=4,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=20,
            pady=10
        )

        # Cantidad de nodos
        frame, self.entrada_cantidad = crear_campo(
            tarjeta,
            "Cantidad de nodos",
            valor_inicial="3"
        )

        frame.grid(
            row=5,
            column=0,
            sticky="ew",
            padx=20,
            pady=10
        )

        crear_boton(
            tarjeta,
            "Generar nodos",
            self.generar_nodos,
            ancho=160
        ).grid(
            row=5,
            column=1,
            sticky="sw",
            padx=20,
            pady=10
        )

        # Contenedor de nodos dinámicos
        self.frame_nodos = ctk.CTkFrame(
            tarjeta,
            fg_color=COLORES["entrada"],
            corner_radius=8
        )

        self.frame_nodos.grid(
            row=6,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=20,
            pady=10
        )

        self.frame_nodos.grid_columnconfigure(
            (1, 2),
            weight=1,
            uniform="nodos"
        )

        # Punto de evaluación
        frame, self.entrada_punto = crear_campo(
            tarjeta,
            "Punto de evaluación (x)",
            placeholder="Ej. 0.45"
        )

        frame.grid(
            row=7,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=20,
            pady=10
        )

        self.etiqueta_modo = ctk.CTkLabel(
            tarjeta,
            text="",
            font=FUENTES["pequena"],
            text_color=COLORES["texto_secundario"],
            wraplength=650,
            justify="left"
        )

        self.etiqueta_modo.grid(
            row=8,
            column=0,
            columnspan=2,
            sticky="w",
            padx=20,
            pady=10
        )

        # Botones principales
        botones = ctk.CTkFrame(
            tarjeta,
            fg_color="transparent"
        )

        botones.grid(
            row=9,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=20,
            pady=20
        )

        crear_boton(
            botones,
            "Interpolar",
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
            hover_color=COLORES["borde"]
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
            hover_color=COLORES["borde"]
        ).pack(
            side="left",
            padx=5
        )


    def generar_nodos(self):

        try:

            cantidad = validar_entero(
                self.entrada_cantidad.get(),
                "Cantidad de nodos",
                minimo=2
            )

            if cantidad > 15:

                raise ValueError(
                    "El máximo permitido es de 15 nodos."
                )

        except ValueError as error:

            messagebox.showerror(
                "Error en los datos",
                str(error),
                parent=self.winfo_toplevel()
            )

            return

        # Conservar los datos anteriores
        valores_x = [
            entrada.get()
            for entrada in self.entradas_x
        ]

        valores_y = [
            entrada.get()
            for entrada in self.entradas_y
        ]

        # Eliminar los campos anteriores
        for widget in self.frame_nodos.winfo_children():

            widget.destroy()

        self.entradas_x = []
        self.entradas_y = []

        encabezados = ["Nodo", "xᵢ", "yᵢ = f(xᵢ)"]

        for i, texto in enumerate(encabezados):

            ctk.CTkLabel(
                self.frame_nodos,
                text=texto,
                font=FUENTES["encabezado"],
                text_color=COLORES["acento"]
            ).grid(
                row=0,
                column=i,
                padx=10,
                pady=10
            )

        # Crear una fila por cada nodo
        for i in range(cantidad):

            ctk.CTkLabel(
                self.frame_nodos,
                text=f"Nodo {i}",
                font=FUENTES["normal"],
                text_color=COLORES["texto"]
            ).grid(
                row=i + 1,
                column=0,
                padx=10,
                pady=5
            )

            entrada_x = ctk.CTkEntry(
                self.frame_nodos,
                height=35,
                font=FUENTES["normal"],
                border_color=COLORES["borde"]
            )

            entrada_x.grid(
                row=i + 1,
                column=1,
                sticky="ew",
                padx=10,
                pady=5
            )

            entrada_y = ctk.CTkEntry(
                self.frame_nodos,
                height=35,
                font=FUENTES["normal"],
                border_color=COLORES["borde"]
            )

            entrada_y.grid(
                row=i + 1,
                column=2,
                sticky="ew",
                padx=10,
                pady=5
            )

            # Recuperar los valores existentes
            if i < len(valores_x):

                entrada_x.insert(0, valores_x[i])

            if i < len(valores_y):

                entrada_y.insert(0, valores_y[i])

            self.entradas_x.append(entrada_x)
            self.entradas_y.append(entrada_y)

        self.actualizar_campos_y()
        self.reiniciar_resultados()


    def actualizar_campos_y(self):

        funcion_conocida = (
            self.modo.get() == "Función conocida"
        )

        for entrada in self.entradas_y:

            entrada.configure(
                state=(
                    "disabled"
                    if funcion_conocida
                    else "normal"
                )
            )


    def cambiar_modo(self, valor=None):

        if self.modo.get() == "Función conocida":

            self.frame_funcion.grid()

            mensaje = (
                "Ingresa la función y los nodos xᵢ. "
                "El programa calculará automáticamente "
                "los valores yᵢ."
            )

        else:

            self.frame_funcion.grid_remove()

            mensaje = (
                "Ingresa manualmente los valores xᵢ "
                "y yᵢ. Sin f(x), se muestra el interpolante, "
                "pero no aplica el error verdadero ni la cota."
            )

        self.etiqueta_modo.configure(
            text=mensaje
        )

        self.actualizar_campos_y()
        self.reiniciar_resultados()


    def cambiar_metodo(self, valor=None):

        self.configurar_tabla()
        self.reiniciar_resultados()


    def crear_polinomio(self):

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
            text="Polinomio de interpolación",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"]
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        self.texto_polinomio = ctk.CTkTextbox(
            tarjeta,
            height=160,
            font=FUENTES["codigo"],
            fg_color=COLORES["entrada"],
            text_color=COLORES["acento"],
            wrap="word"
        )

        self.texto_polinomio.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )


    def crear_resultados(self):

        contenedor = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        contenedor.grid(
            row=3,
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

        datos = [
            (
                "valor_exacto",
                "Valor exacto",
                COLORES["acento"]
            ),
            (
                "valor_aproximado",
                "Valor aproximado",
                COLORES["exito"]
            ),
            (
                "error_absoluto",
                "Error absoluto",
                COLORES["advertencia"]
            ),
            (
                "error_relativo",
                "Error relativo",
                COLORES["acento"]
            ),
            (
                "error_porcentual",
                "Error porcentual",
                COLORES["advertencia"]
            ),
            (
                "cota_error",
                "Cota del error",
                COLORES["turquesa"]
            )
        ]

        self.etiquetas_resultados = {}

        for i, (clave, titulo, color) in enumerate(datos):

            tarjeta, etiqueta = crear_tarjeta_resultado(
                contenedor,
                titulo,
                "---",
                color
            )

            tarjeta.grid(
                row=i // 3,
                column=i % 3,
                sticky="nsew",
                padx=5,
                pady=5
            )

            self.etiquetas_resultados[clave] = etiqueta

        self.etiqueta_estado = ctk.CTkLabel(
            contenedor,
            text="",
            font=FUENTES["normal"],
            wraplength=700,
            justify="left"
        )

        self.etiqueta_estado.grid(
            row=2,
            column=0,
            columnspan=3,
            sticky="w",
            padx=10,
            pady=10
        )


    def crear_procedimiento(self):

        tarjeta = crear_tarjeta(self)

        tarjeta.grid(
            row=4,
            column=0,
            sticky="ew",
            padx=25,
            pady=10
        )

        self.titulo_tabla = ctk.CTkLabel(
            tarjeta,
            text="Tabla del procedimiento",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"]
        )

        self.titulo_tabla.pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        self.frame_tabla = ctk.CTkFrame(
            tarjeta,
            fg_color="transparent"
        )

        self.frame_tabla.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.tabla = None

        ctk.CTkLabel(
            tarjeta,
            text="Desarrollo paso a paso",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"]
        ).pack(
            anchor="w",
            padx=20,
            pady=10
        )

        self.texto_procedimiento = ctk.CTkTextbox(
            tarjeta,
            height=400,
            font=FUENTES["codigo"],
            fg_color=COLORES["entrada"],
            text_color=COLORES["texto"],
            wrap="word"
        )

        self.texto_procedimiento.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )


    def configurar_tabla(self, cantidad=None):

        for widget in self.frame_tabla.winfo_children():

            widget.destroy()

        if self.metodo.get() == "Lagrange":

            self.titulo_tabla.configure(
                text="Polinomios base de Lagrange"
            )

            columnas = (
                "i",
                "xᵢ",
                "yᵢ",
                "Lᵢ(x)",
                "Lᵢ evaluado",
                "Término",
                "Aporte"
            )

        else:

            self.titulo_tabla.configure(
                text="Tabla de diferencias divididas"
            )

            if cantidad is None:

                cantidad = max(
                    2,
                    len(self.entradas_x)
                )

            columnas = ["xᵢ", "f[xᵢ]"]

            for orden in range(1, cantidad):

                columnas.append(
                    f"Orden {orden}"
                )

            columnas = tuple(columnas)

        contenedor, self.tabla = crear_tabla(
            self.frame_tabla,
            columnas,
            altura=8
        )

        contenedor.pack(
            fill="both",
            expand=True
        )

        if self.metodo.get() == "Lagrange":

            self.tabla.column(
                "Lᵢ(x)",
                width=250
            )

            self.tabla.column(
                "Término",
                width=250
            )


    def crear_grafica(self):

        tarjeta = crear_tarjeta(self)

        tarjeta.grid(
            row=5,
            column=0,
            sticky="ew",
            padx=25,
            pady=(10, 25)
        )

        ctk.CTkLabel(
            tarjeta,
            text="Gráfica de interpolación",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"]
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        self.panel_grafica = PanelGrafica(
            tarjeta
        )

        self.panel_grafica.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )


    def calcular(self):

        self.reiniciar_resultados()

        try:

            cantidad = validar_entero(
                self.entrada_cantidad.get(),
                "Cantidad de nodos",
                minimo=2
            )

            if cantidad != len(self.entradas_x):

                raise ValueError(
                    "Presiona Generar nodos después "
                    "de modificar la cantidad."
                )

            nodos = []

            for i, entrada in enumerate(self.entradas_x):

                nodos.append(
                    validar_numero(
                        entrada.get(),
                        f"Nodo x{i}"
                    )
                )

            punto = validar_numero(
                self.entrada_punto.get(),
                "Punto de evaluación"
            )

            funcion = None
            valores = None

            if self.modo.get() == "Función conocida":

                funcion = self.entrada_funcion.get().strip()

                if not funcion:

                    raise ValueError(
                        "Debes ingresar una función."
                    )

            else:

                valores = []

                for i, entrada in enumerate(self.entradas_y):

                    valores.append(
                        validar_numero(
                            entrada.get(),
                            f"Valor y{i}"
                        )
                    )

            # Seleccionar el algoritmo
            if self.metodo.get() == "Lagrange":

                resultado = calcular_lagrange(
                    nodos,
                    punto,
                    funcion_texto=funcion,
                    valores=valores
                )

            else:

                resultado = calcular_diferencias_divididas(
                    nodos,
                    punto,
                    funcion_texto=funcion,
                    valores=valores
                )

            self.resultado = resultado

            self.mostrar_valores_nodos()
            self.mostrar_polinomio()
            self.mostrar_resultados()
            self.mostrar_tabla()
            self.generar_procedimiento()

        except (ValueError, ArithmeticError) as error:

            self.reiniciar_resultados()

            messagebox.showerror(
                "Error en los datos",
                str(error),
                parent=self.winfo_toplevel()
            )

            return

        # Generar la gráfica
        try:

            figura = graficar_interpolacion(
                self.resultado
            )

            self.panel_grafica.mostrar(figura)

        except Exception as error:

            messagebox.showwarning(
                "Error de visualización",
                "El cálculo fue realizado, pero no "
                f"se pudo generar la gráfica:\n{error}",
                parent=self.winfo_toplevel()
            )


    def mostrar_valores_nodos(self):

        if self.modo.get() != "Función conocida":

            return

        valores = self.resultado["valores"]

        for entrada, valor in zip(
            self.entradas_y,
            valores
        ):

            entrada.configure(state="normal")

            entrada.delete(0, "end")

            entrada.insert(
                0,
                self.formatear(valor)
            )

            entrada.configure(state="disabled")


    def mostrar_polinomio(self):

        resultado = self.resultado

        grado = resultado["grado"]

        if resultado["metodo"] == "Diferencias divididas de Newton":
            forma = self.forma_newton(resultado)
            texto = (
                f"Método: {resultado['metodo']}\n"
                f"Grado: {grado}\n\n"
                "Forma de Newton (por coeficientes y nodos):\n"
                f"P_{grado}(x) = {forma}\n\n"
                "Forma expandida:\n"
                f"P_{grado}(x) = {resultado['polinomio_expandido']}"
            )
        else:
            texto = (
                f"Método: {resultado['metodo']}\n"
                f"Grado máximo: {grado}\n\n"
                f"P_{grado}(x) = "
                f"{resultado['polinomio']}\n\n"
                "Forma expandida:\n"
                f"P_{grado}(x) = "
                f"{resultado['polinomio_expandido']}"
            )

        self.actualizar_textbox(
            self.texto_polinomio,
            texto
        )


    def forma_newton(self, resultado):
        """Presenta los términos en la base de Newton sin expandirlos."""
        partes = []
        nodos = resultado["nodos"]

        for orden, coeficiente in enumerate(resultado["coeficientes"]):
            magnitud = self.formatear(abs(coeficiente))
            if orden == 0:
                partes.append(
                    ("-" if coeficiente < 0 else "") + magnitud
                )
                continue

            base = "".join(
                f"(x - ({self.formatear(nodo)}))"
                for nodo in nodos[:orden]
            )
            signo = " - " if coeficiente < 0 else " + "
            partes.append(f"{signo}{magnitud}*{base}")

        return "".join(partes)


    def mostrar_resultados(self):

        resultado = self.resultado

        for clave, etiqueta in (
            self.etiquetas_resultados.items()
        ):

            valor = resultado.get(clave)

            if resultado.get("funcion") is None and clave in (
                "valor_exacto",
                "error_absoluto",
                "error_relativo",
                "error_porcentual",
                "cota_error",
            ):
                texto = "No aplica"
            elif clave == "cota_error" and valor is None:
                texto = "No certificada"
            else:
                texto = self.formatear(valor)

            if clave == "error_porcentual":

                if valor is not None:

                    texto += "%"

            etiqueta.configure(text=texto)

        mensajes = []
        color = COLORES["exito"]

        if resultado.get("extrapolacion"):
            mensajes.append(
                "Advertencia: el punto está fuera del intervalo de los nodos; "
                "se está realizando extrapolación."
            )
            color = COLORES["advertencia"]

        if resultado["funcion"] is None:
            mensajes.append(
                "Interpolante calculado. Para obtener el error verdadero "
                "y certificar la cota debes ingresar f(x)."
            )
            color = COLORES["advertencia"]
        elif resultado.get("cota_error") is None:
            detalle = resultado.get("diagnostico_cota") or (
                "No se pudo demostrar un máximo para la derivada "
                "en el intervalo requerido."
            )
            mensajes.append(f"Cota no certificada: {detalle}")
            color = COLORES["advertencia"]
        else:
            mensajes.append("Interpolación realizada correctamente.")

        mensaje = " ".join(mensajes)

        self.etiqueta_estado.configure(
            text=mensaje,
            text_color=color
        )


    def mostrar_tabla(self):

        resultado = self.resultado

        if self.metodo.get() == "Lagrange":

            filas = []

            for paso in resultado["pasos"]:

                filas.append((
                    paso["indice"],
                    self.formatear(paso["xi"]),
                    self.formatear(paso["yi"]),
                    str(paso["Li"]),
                    self.formatear(paso["Li_evaluado"]),
                    str(paso["termino"]),
                    self.formatear(paso["aporte"])
                ))

        else:

            nodos = resultado["nodos"]
            tabla = resultado["tabla"]

            self.configurar_tabla(
                cantidad=len(nodos)
            )

            filas = []

            for i, nodo in enumerate(nodos):

                fila = [
                    self.formatear(nodo)
                ]

                for valor in tabla[i]:

                    fila.append(
                        self.formatear(valor)
                        if valor is not None
                        else ""
                    )

                filas.append(fila)

        llenar_tabla(
            self.tabla,
            filas
        )


    def generar_procedimiento(self):

        resultado = self.resultado

        nodos = resultado["nodos"]
        valores = resultado["valores"]

        grado = resultado["grado"]
        punto = resultado["punto"]

        texto = (
            "DATOS DEL EJERCICIO\n"
            "----------------------------------------\n"
            f"Método: {resultado['metodo']}\n"
            f"Cantidad de nodos: {len(nodos)}\n"
            f"Grado máximo: {grado}\n"
            f"Punto de evaluación: {punto}\n\n"
        )

        if resultado["funcion"] is not None:

            texto += (
                f"Función: {resultado['funcion']}\n\n"
            )

        texto += "NODOS DE INTERPOLACIÓN\n"

        for i, (xi, yi) in enumerate(
            zip(nodos, valores)
        ):

            texto += (
                f"x{i} = {self.formatear(xi)}, "
                f"y{i} = {self.formatear(yi)}\n"
            )

        if self.metodo.get() == "Lagrange":

            texto += self.procedimiento_lagrange()

        else:

            texto += self.procedimiento_newton()

        texto += (
            "\nPOLINOMIO RESULTANTE\n"
            "----------------------------------------\n"
            f"P_{grado}(x) = "
            f"{resultado['polinomio_expandido']}\n\n"
            "EVALUACIÓN DEL POLINOMIO\n"
            "----------------------------------------\n"
            f"P_{grado}({punto}) = "
            f"{self.formatear(resultado['valor_aproximado'])}"
            "\n\n"
        )

        texto += self.procedimiento_error()

        if resultado.get("extrapolacion"):

            texto += (
                "\nADVERTENCIA\n"
                "El punto de evaluación se encuentra "
                "fuera del intervalo de interpolación.\n"
            )

        self.actualizar_textbox(
            self.texto_procedimiento,
            texto
        )


    def procedimiento_lagrange(self):

        resultado = self.resultado

        punto = resultado["punto"]

        texto = (
            "\n1. FÓRMULA DE LAGRANGE\n"
            "----------------------------------------\n"
            "P_n(x) = SUMA [y_i * L_i(x)]\n\n"
            "L_i(x) = PRODUCTO [(x-x_j)/(x_i-x_j)]\n"
            "Para todos los índices j diferentes de i.\n\n"
            "2. CONSTRUCCIÓN DE POLINOMIOS BASE\n"
            "----------------------------------------\n"
        )

        aportes = []

        for paso in resultado["pasos"]:

            i = paso["indice"]

            texto += (
                f"Polinomio base L_{i}(x):\n"
                f"L_{i}(x) = {paso['Li']}\n"
                f"L_{i}({punto}) = "
                f"{self.formatear(paso['Li_evaluado'])}\n"
                f"y{i} = {self.formatear(paso['yi'])}\n"
                f"Término: {paso['termino']}\n"
                f"Aporte: "
                f"{self.formatear(paso['aporte'])}\n\n"
            )

            aportes.append(
                f"({self.formatear(paso['aporte'])})"
            )

        texto += (
            "3. SUMA DE LOS APORTES\n"
            "----------------------------------------\n"
            f"P({punto}) = "
            + " + ".join(aportes)
            + "\n"
            f"P({punto}) = "
            f"{self.formatear(resultado['valor_aproximado'])}"
            "\n"
        )

        return texto


    def procedimiento_newton(self):

        resultado = self.resultado

        texto = (
            "\n1. FÓRMULA DE DIFERENCIAS DIVIDIDAS\n"
            "----------------------------------------\n"
            "f[x_i,...,x_{i+j}] = "
            "(f[x_{i+1},...,x_{i+j}] - "
            "f[x_i,...,x_{i+j-1}])/(x_{i+j} - x_i)\n\n"
            "2. CONSTRUCCIÓN DE LA TABLA\n"
            "----------------------------------------\n"
        )

        for paso in resultado["pasos"]:
            fila = paso["fila"]
            orden = paso["orden"]
            if orden == 1:
                numerador_formula = (
                    f"f[x_{fila + 1}] - f[x_{fila}]"
                )
            else:
                numerador_formula = (
                    f"f[x_{fila + 1},...,x_{fila + orden}] - "
                    f"f[x_{fila},...,x_{fila + orden - 1}]"
                )
            indice_final = fila + orden
            texto += (
                f"f[x_{fila},...,x_{indice_final}] = "
                f"({numerador_formula}) / "
                f"(x_{indice_final} - x_{fila})\n"
                f"= ({self.formatear(paso['numerador'])}) / "
                f"({self.formatear(paso['denominador'])})"
                f" = {self.formatear(paso['resultado'])}\n\n"
            )

        texto += (
            "3. COEFICIENTES DEL POLINOMIO\n"
            "----------------------------------------\n"
        )

        for i, coeficiente in enumerate(
            resultado["coeficientes"]
        ):

            texto += (
                f"b{i} = "
                f"{self.formatear(coeficiente)}\n"
            )

        texto += (
            "\n4. CONSTRUCCIÓN DEL POLINOMIO\n"
            "----------------------------------------\n"
            "P_n(x) = b0 + b1(x-x0) + "
            "b2(x-x0)(x-x1) + ...\n\n"
        )

        for termino in resultado["terminos"]:

            texto += (
                f"Término de orden {termino['orden']}:\n"
                f"{termino['termino']}\n\n"
            )

        return texto


    def procedimiento_error(self):

        resultado = self.resultado

        if resultado["funcion"] is None:

            return (
                "ANÁLISIS DEL ERROR\n"
                "----------------------------------------\n"
                "No se conoce la función original.\n"
                "Por tanto, no se puede calcular el "
                "error verdadero ni la cota del error "
                "a partir de su derivada.\n"
                "Cota del error: no disponible para datos "
                "tabulados sin función conocida.\n"
            )

        exacto = resultado["valor_exacto"]
        aproximado = resultado["valor_aproximado"]

        absoluto = resultado["error_absoluto"]
        relativo = resultado["error_relativo"]
        porcentual = resultado["error_porcentual"]

        texto = (
            "ANÁLISIS DEL ERROR\n"
            "----------------------------------------\n"
            f"Valor exacto: {self.formatear(exacto)}\n"
            f"Valor aproximado: "
            f"{self.formatear(aproximado)}\n\n"
            "Error absoluto:\n"
            "Ea = |f(x) - P_n(x)|\n"
            f"Ea = |{self.formatear(exacto)} - "
            f"({self.formatear(aproximado)})|\n"
            f"Ea = {self.formatear(absoluto)}\n\n"
        )

        if relativo is not None:

            texto += (
                "Error relativo:\n"
                "Er = Ea / |f(x)|\n"
                f"Er = {self.formatear(relativo)}\n\n"
                "Error porcentual:\n"
                "Ep = Er * 100\n"
                f"Ep = {self.formatear(porcentual)}%\n\n"
            )

        else:

            texto += (
                "El error relativo y porcentual son "
                "indefinidos porque el valor exacto "
                "es cero.\n\n"
            )

        orden = resultado["grado"] + 1
        intervalo = resultado.get("intervalo_cota")
        M = resultado.get("M")
        cota = resultado.get("cota_error")
        producto = resultado.get("producto_diferencias")
        factorial = resultado.get("factorial_cota")
        factores = " * ".join(
            f"|{resultado['punto']} - ({nodo})|"
            for nodo in resultado["nodos"]
        )

        texto += (
            "COTA DEL ERROR DE INTERPOLACIÓN\n"
            "----------------------------------------\n"
            "|R_n(x)| <= M/(n+1)! * "
            "PRODUCTO |x-x_i|\n"
            f"Orden de la derivada: {orden}\n"
            f"Derivada de orden {orden}: "
            f"{resultado.get('derivada_residuo')}\n"
        )

        if intervalo is not None:
            texto += (
                f"Intervalo cerrado usado para nodos y punto: "
                f"[{self.formatear(intervalo[0])}, "
                f"{self.formatear(intervalo[1])}]\n"
            )

        texto += (
            f"Factorial: ({orden})! = {factorial}\n"
            f"Producto de diferencias: {factores}\n"
            f"Producto evaluado: {self.formatear(producto)}\n"
        )

        if resultado.get("cota_certificada") and cota is not None:
            if resultado.get("caso_nodo_cota"):
                texto += (
                    "El punto coincide con un nodo; el producto es cero "
                    "y el polinomio interpola exactamente ese valor.\n"
                    "No se necesita calcular M para concluir que el error "
                    "en este punto es cero.\n"
                    "Sustitución: |R_n(x)| <= M/"
                    f"{factorial} * 0 = 0\n"
                    "Cota certificada del error: 0\n"
                )
            else:
                texto += (
                    f"M = max |f^({orden})(t)| = "
                    f"{resultado.get('M_expresion')}\n"
                    f"M evaluado: {self.formatear(M)}\n"
                    "Sustitución: |R_n(x)| <= "
                    f"({resultado.get('M_expresion')})/{factorial} * "
                    f"({resultado.get('producto_diferencias_expresion')})\n"
                    f"Cota del error: {resultado.get('cota_expresion')} "
                    f"≈ {self.formatear(cota)}\n"
                )
        else:
            estimacion = resultado.get("estimacion_M")
            if estimacion is not None:
                texto += (
                    "Máximo explorado numéricamente (solo estimación, "
                    "no certificado): "
                    f"{self.formatear(estimacion)}\n"
                )
            texto += (
                "No se muestra una cota numérica porque no fue posible "
                "certificar M en todo el intervalo.\n"
                f"Motivo: {resultado.get('diagnostico_cota') or 'No hay una función original disponible.'}\n"
            )

        return texto


    def actualizar_textbox(self, componente, texto):

        mostrar_procedimiento(componente, texto)

    def formatear(self, valor):

        if valor is None:

            return "---"

        return f"{float(valor):.10g}"


    def reiniciar_resultados(self):

        self.resultado = None

        for etiqueta in self.etiquetas_resultados.values():

            etiqueta.configure(text="---")

        self.etiqueta_estado.configure(text="")

        if self.tabla is not None:

            limpiar_tabla(self.tabla)

        self.panel_grafica.limpiar()

        # Eliminar valores calculados anteriormente
        if self.modo.get() == "Función conocida":

            for entrada in self.entradas_y:

                entrada.configure(state="normal")
                entrada.delete(0, "end")
                entrada.configure(state="disabled")

        self.actualizar_textbox(
            self.texto_polinomio,
            "Aquí se mostrará el polinomio obtenido."
        )

        self.actualizar_textbox(
            self.texto_procedimiento,
            "Ingresa los datos y presiona Interpolar "
            "para visualizar el procedimiento."
        )


    def limpiar(self):

        self.entrada_funcion.delete(0, "end")

        self.entrada_punto.delete(0, "end")

        for entrada in self.entradas_x:

            entrada.delete(0, "end")

        for entrada in self.entradas_y:

            entrada.configure(state="normal")
            entrada.delete(0, "end")

        self.entrada_cantidad.delete(0, "end")
        self.entrada_cantidad.insert(0, "3")

        self.generar_nodos()
        self.configurar_tabla()
        self.reiniciar_resultados()


    def cargar_ejemplo(self):

        self.limpiar()

        if self.modo.get() == "Función conocida":

            self.entrada_funcion.insert(
                0,
                "cos(x)"
            )

            nodos = [0, 0.6, 0.9]

            punto = 0.45

        else:

            nodos = [0, 1, 2]
            valores = [1, 3, 7]

            punto = 1.5

            for entrada, valor in zip(
                self.entradas_y,
                valores
            ):

                entrada.insert(0, str(valor))

        for entrada, nodo in zip(
            self.entradas_x,
            nodos
        ):

            entrada.insert(0, str(nodo))

        self.entrada_punto.insert(
            0,
            str(punto)
        )











