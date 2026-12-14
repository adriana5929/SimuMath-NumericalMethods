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

from metodos.taylor import calcular_taylor

from utilidades.funciones import x

from utilidades.graficas import graficar_taylor

from utilidades.validaciones import (
    validar_entero,
    validar_numero
)


from interfaz.desplazamiento import Desplazable

class VistaTaylor(Desplazable):

    def __init__(self, padre):

        super().__init__(
            padre,
            fg_color=COLORES["fondo"],
            corner_radius=0
        )

        self.grid_columnconfigure(0, weight=1)

        self.resultado = None

        self.crear_encabezado_vista()
        self.crear_formulario()
        self.crear_polinomio()
        self.crear_resultados()
        self.crear_procedimiento()
        self.crear_grafica()

        self.reiniciar_resultados()


    def crear_encabezado_vista(self):

        encabezado = crear_encabezado(
            self,
            "Series de Taylor",
            "Aproxima funciones mediante polinomios "
            "y analiza el error de aproximación."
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
            pady=(20, 10)
        )

        # Función matemática
        frame, self.entrada_funcion = crear_campo(
            tarjeta,
            "Función f(x)",
            placeholder="Ej. exp(x)"
        )

        frame.grid(
            row=1,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=20,
            pady=10
        )

        # Centro de expansión
        frame, self.entrada_centro = crear_campo(
            tarjeta,
            "Centro de expansión (a)",
            valor_inicial="0"
        )

        frame.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=20,
            pady=10
        )

        # Grado del polinomio
        frame, self.entrada_grado = crear_campo(
            tarjeta,
            "Grado del polinomio (n)",
            valor_inicial="3"
        )

        frame.grid(
            row=2,
            column=1,
            sticky="ew",
            padx=20,
            pady=10
        )

        # Punto de evaluación
        frame, self.entrada_punto = crear_campo(
            tarjeta,
            "Punto de evaluación (x)",
            placeholder="Ej. 0.5"
        )

        frame.grid(
            row=3,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=20,
            pady=10
        )

        ctk.CTkLabel(
            tarjeta,
            text=(
                "Funciones admitidas: exp(x), sin(x), "
                "cos(x), ln(x), x^2, sqrt(x), entre otras."
            ),
            font=FUENTES["pequena"],
            text_color=COLORES["texto_secundario"],
            wraplength=650,
            justify="left"
        ).grid(
            row=4,
            column=0,
            columnspan=2,
            sticky="w",
            padx=20,
            pady=5
        )

        # Botones
        botones = ctk.CTkFrame(
            tarjeta,
            fg_color="transparent"
        )

        botones.grid(
            row=5,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=20,
            pady=20
        )

        crear_boton(
            botones,
            "Calcular Taylor",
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
            text="Polinomio de Taylor obtenido",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"]
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        self.texto_polinomio = ctk.CTkTextbox(
            tarjeta,
            height=140,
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

        ctk.CTkLabel(
            tarjeta,
            text="Tabla de construcción del polinomio",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"]
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        columnas = (
            "Orden",
            "Derivada",
            "f^(k)(a)",
            "Factorial",
            "Coeficiente",
            "Término"
        )

        contenedor, self.tabla = crear_tabla(
            tarjeta,
            columnas,
            altura=8
        )

        contenedor.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.tabla.column(
            "Derivada",
            width=180
        )

        self.tabla.column(
            "Término",
            width=220
        )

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
            height=380,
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
            text="Comparación gráfica",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"]
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        ctk.CTkLabel(
            tarjeta,
            text=(
                "Compara la función original con "
                "el polinomio de Taylor obtenido."
            ),
            font=FUENTES["normal"],
            text_color=COLORES["texto_secundario"]
        ).pack(
            anchor="w",
            padx=20,
            pady=5
        )

        self.panel_grafica = PanelGrafica(tarjeta)

        self.panel_grafica.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )


    def calcular(self):

        self.reiniciar_resultados()

        try:

            funcion = self.entrada_funcion.get().strip()

            if not funcion:

                raise ValueError(
                    "Debes ingresar una función matemática."
                )

            centro = validar_numero(
                self.entrada_centro.get(),
                "Centro de expansión"
            )

            grado = validar_entero(
                self.entrada_grado.get(),
                "Grado",
                minimo=0
            )

            punto = validar_numero(
                self.entrada_punto.get(),
                "Punto de evaluación"
            )

            if grado > 20:

                raise ValueError(
                    "El grado máximo permitido es 20."
                )

            # Ejecutar el algoritmo matemático
            self.resultado = calcular_taylor(
                funcion,
                centro,
                grado,
                punto
            )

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

        # Generar la gráfica por separado
        try:

            figura = graficar_taylor(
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


    def mostrar_polinomio(self):

        resultado = self.resultado

        grado = resultado["grado"]
        centro = resultado["centro"]

        polinomio = resultado["polinomio"]
        expandido = resultado["polinomio_expandido"]

        texto = (
            f"Grado: {grado}\n"
            f"Centro de expansión: {centro}\n\n"
            f"P_{grado}(x) = {polinomio}\n\n"
            f"Forma expandida:\n"
            f"P_{grado}(x) = {expandido}"
        )

        self.actualizar_textbox(
            self.texto_polinomio,
            texto
        )


    def mostrar_resultados(self):

        for clave, etiqueta in self.etiquetas_resultados.items():

            valor = self.resultado.get(clave)

            if clave == "cota_error" and valor is None:
                texto = "No certificada"
            else:
                texto = self.formatear(valor)

            if clave == "error_porcentual" and valor is not None:

                texto += "%"

            etiqueta.configure(text=texto)

        cota = self.resultado.get("cota_error")

        if cota is None:

            detalle = self.resultado.get("diagnostico_cota") or (
                "No se pudo demostrar el máximo de la derivada "
                "en el intervalo."
            )
            mensaje = f"Cota no certificada: {detalle}"

            color = COLORES["advertencia"]

        else:

            mensaje = (
                "Se calculó el polinomio y la "
                "cota del residuo de Lagrange."
            )

            color = COLORES["exito"]

        self.etiqueta_estado.configure(
            text=mensaje,
            text_color=color
        )


    def mostrar_tabla(self):

        filas = []

        for paso in self.resultado["pasos"]:

            filas.append((
                paso["orden"],
                str(paso["derivada"]),
                str(paso["valor_derivada"]),
                str(paso["factorial"]),
                str(paso["coeficiente"]),
                str(paso["termino"])
            ))

        llenar_tabla(
            self.tabla,
            filas
        )


    def generar_procedimiento(self):

        resultado = self.resultado

        funcion = resultado["funcion"]
        centro = resultado["centro"]
        grado = resultado["grado"]
        punto = resultado["punto"]

        exacto = resultado["valor_exacto"]
        aproximado = resultado["valor_aproximado"]

        absoluto = resultado["error_absoluto"]
        relativo = resultado["error_relativo"]
        porcentual = resultado["error_porcentual"]

        derivada_residuo = resultado.get(
            "derivada_residuo"
        )

        M = resultado.get("M")
        cota = resultado.get("cota_error")
        M_expresion = resultado.get("M_expresion")
        factorial_cota = resultado.get("factorial_cota")
        cota_certificada = resultado.get("cota_certificada", False)

        texto = (
            "DATOS DEL EJERCICIO\n"
            "----------------------------------------\n"
            f"f(x) = {funcion}\n"
            f"a = {centro}\n"
            f"n = {grado}\n"
            f"x = {punto}\n\n"

            "1. FÓRMULA DE TAYLOR\n"
            "----------------------------------------\n"
            "P_n(x) = SUMA [f^(k)(a)/k!]*(x-a)^k\n"
            "Desde k = 0 hasta k = n.\n\n"

            "2. CONSTRUCCIÓN DE LOS TÉRMINOS\n"
            "----------------------------------------\n"
        )

        for paso in resultado["pasos"]:

            orden = paso["orden"]
            derivada = paso["derivada"]
            valor = paso["valor_derivada"]
            factorial = paso["factorial"]
            coeficiente = paso["coeficiente"]
            termino = paso["termino"]

            texto += (
                f"Orden k = {orden}\n"
                f"Derivada: {derivada}\n"
                f"Evaluación en a: {valor}\n"
                f"Factorial: {factorial}\n"
                f"Coeficiente: ({valor})/({factorial})"
                f" = {coeficiente}\n"
                f"Término: {termino}\n\n"
            )

        texto += (
            "3. POLINOMIO RESULTANTE\n"
            "----------------------------------------\n"
            f"P_{grado}(x) = "
            f"{resultado['polinomio_expandido']}\n\n"

            "4. EVALUACIÓN EN EL PUNTO\n"
            "----------------------------------------\n"
            f"f({punto}) = {exacto:.12g}\n"
            f"P_{grado}({punto}) = {aproximado:.12g}\n\n"

            "5. ERROR ABSOLUTO\n"
            "----------------------------------------\n"
            "Ea = |f(x) - P_n(x)|\n"
            f"Ea = |{exacto:.12g} - "
            f"({aproximado:.12g})|\n"
            f"Ea = {absoluto:.12g}\n\n"

            "6. ERROR RELATIVO\n"
            "----------------------------------------\n"
            "Er = Ea / |f(x)|\n"
        )

        if relativo is not None:

            texto += (
                f"Er = {absoluto:.12g} / "
                f"|{exacto:.12g}|\n"
                f"Er = {relativo:.12g}\n\n"
            )

        else:

            texto += (
                "Indefinido: el valor exacto es cero.\n\n"
            )

        texto += (
            "7. ERROR PORCENTUAL\n"
            "----------------------------------------\n"
            "Ep = Er * 100\n"
        )

        if porcentual is not None:

            texto += (
                f"Ep = {relativo:.12g} * 100\n"
                f"Ep = {porcentual:.12g}%\n\n"
            )

        else:

            texto += "Error porcentual indefinido.\n\n"

        texto += (
            "8. COTA DEL RESIDUO DE LAGRANGE\n"
            "----------------------------------------\n"
            "|R_n(x)| <= M*|x-a|^(n+1)/(n+1)!\n\n"
            f"Orden de la derivada: {grado + 1}\n"
            f"Derivada: {derivada_residuo}\n"
            f"Intervalo: [{min(centro, punto)}, "
            f"{max(centro, punto)}]\n"
            f"Factorial: ({grado + 1})! = {factorial_cota}\n"
            f"Distancia: |{punto} - ({centro})| = "
            f"{resultado.get('desplazamiento_cota')}\n"
        )

        if cota_certificada and cota is not None:

            if resultado.get("caso_centro_cota"):
                texto += (
                    "El punto de evaluación coincide con el centro.\n"
                    "El factor |x-a|^(n+1) es cero; no es necesario "
                    "calcular M para concluir que el residuo es cero.\n"
                    f"Sustitución: |R_{grado}(x)| <= M * 0 / "
                    f"{factorial_cota} = 0\n"
                    "Cota certificada del error: 0\n"
                )
            else:
                candidatos = resultado.get("candidatos_M") or ()
                texto += (
                    f"M = max |f^({grado + 1})(t)| = "
                    f"{M_expresion}\n"
                    f"M evaluado: {M:.12g}\n"
                    "Candidatos revisados (extremos y puntos críticos):\n"
                )
                for candidato in candidatos:
                    valor_candidato = abs(
                        derivada_residuo.subs(x, candidato)
                    )
                    texto += (
                        f"t = {candidato}: "
                        f"|f^({grado + 1})(t)| = "
                        f"{valor_candidato}\n"
                    )
                texto += (
                    f"\nSustitución: |R_{grado}(x)| <= "
                    f"({M_expresion}) * "
                    f"|{punto} - ({centro})|^{grado + 1}"
                    f" / {factorial_cota}\n"
                    f"Cota del error: {resultado.get('cota_expresion')} "
                    f"≈ {cota:.12g}\n"
                )

        else:
            estimacion = resultado.get("estimacion_M")
            if estimacion is not None:
                texto += (
                    "M estimado numéricamente (no certificado): "
                    f"{estimacion:.12g}\n"
                )
            texto += (
                "No se presenta una cota porque no se pudo certificar "
                "el máximo de la derivada en todo el intervalo.\n"
                f"Motivo: {resultado.get('diagnostico_cota') or 'No disponible.'}\n"
            )

        self.actualizar_textbox(
            self.texto_procedimiento,
            texto
        )


    def actualizar_textbox(self, componente, texto):

        mostrar_procedimiento(componente, texto)

    def formatear(self, valor):

        if valor is None:

            return "No disponible"

        return f"{float(valor):.10g}"


    def reiniciar_resultados(self):

        self.resultado = None

        for etiqueta in self.etiquetas_resultados.values():

            etiqueta.configure(text="---")

        self.etiqueta_estado.configure(text="")

        limpiar_tabla(self.tabla)

        self.panel_grafica.limpiar()

        self.actualizar_textbox(
            self.texto_polinomio,
            "Aquí se mostrará el polinomio obtenido."
        )

        self.actualizar_textbox(
            self.texto_procedimiento,
            "Ingresa los datos y presiona "
            "'Calcular Taylor' para visualizar "
            "el procedimiento matemático."
        )


    def limpiar(self):

        self.entrada_funcion.delete(0, "end")

        self.entrada_centro.delete(0, "end")
        self.entrada_centro.insert(0, "0")

        self.entrada_grado.delete(0, "end")
        self.entrada_grado.insert(0, "3")

        self.entrada_punto.delete(0, "end")

        self.reiniciar_resultados()


    def cargar_ejemplo(self):

        self.limpiar()

        self.entrada_funcion.insert(
            0,
            "exp(x)"
        )

        self.entrada_punto.insert(
            0,
            "0.5"
        )






