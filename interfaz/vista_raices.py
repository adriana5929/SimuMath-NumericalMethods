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
    limpiar_tabla
)

from interfaz.componentes_graficos import PanelGrafica

from metodos.biseccion import calcular_biseccion
from metodos.newton_raphson import calcular_newton_raphson
from metodos.secante import calcular_secante
from metodos.falsa_posicion import calcular_falsa_posicion

from utilidades.graficas import (
    graficar_raices,
    graficar_convergencia
)

from utilidades.validaciones import (
    validar_entero,
    validar_tolerancia
)


from interfaz.desplazamiento import Desplazable

class VistaRaices(Desplazable):

    def __init__(self, padre):

        super().__init__(
            padre,
            fg_color=COLORES["fondo"],
            corner_radius=0
        )

        self.grid_columnconfigure(0, weight=1)

        self.metodo = ctk.StringVar(
            value="Bisección"
        )

        self.resultado = None
        self.tolerancia_actual = None
        self.iteracion_actual = 1

        self.crear_encabezado_vista()
        self.crear_formulario()
        self.crear_resultados()
        self.crear_procedimiento()
        self.crear_graficas()

        self.cambiar_metodo()


    def crear_encabezado_vista(self):

        encabezado = crear_encabezado(
            self,
            "Búsqueda de raíces",
            "Encuentra las soluciones de una función "
            "mediante métodos numéricos."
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
            text="Selecciona el método numérico",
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

        selector = ctk.CTkSegmentedButton(
            tarjeta,
            values=[
                "Bisección",
                "Newton-Raphson",
                "Secante",
                "Falsa posición"
            ],
            variable=self.metodo,
            command=self.cambiar_metodo,
            font=FUENTES["normal"],
            selected_color=COLORES["principal"],
            selected_hover_color=COLORES["principal_hover"]
        )

        selector.grid(
            row=1,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=20,
            pady=10
        )

        self.descripcion_metodo = ctk.CTkLabel(
            tarjeta,
            text="",
            font=FUENTES["pequena"],
            text_color=COLORES["texto_secundario"],
            wraplength=650,
            justify="left"
        )

        self.descripcion_metodo.grid(
            row=2,
            column=0,
            columnspan=2,
            sticky="w",
            padx=20,
            pady=10
        )

        # Función matemática
        frame, self.entrada_funcion = crear_campo(
            tarjeta,
            "Función f(x)",
            placeholder="Ej. x^3 - x - 2"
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
            text="Ejemplos: x^2 - 4, cos(x) - x, exp(x) - 3",
            font=FUENTES["pequena"],
            text_color=COLORES["texto_secundario"]
        ).grid(
            row=4,
            column=0,
            columnspan=2,
            sticky="w",
            padx=20
        )

        # Contenedor de parámetros variables
        self.frame_parametros = ctk.CTkFrame(
            tarjeta,
            fg_color="transparent"
        )

        self.frame_parametros.grid(
            row=5,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=10,
            pady=10
        )

        self.frame_parametros.grid_columnconfigure(
            (0, 1),
            weight=1,
            uniform="parametros"
        )

        self.entradas_parametros = {}

        # Tolerancia
        frame, self.entrada_tolerancia = crear_campo(
            tarjeta,
            "Tolerancia",
            valor_inicial="0.00001"
        )

        frame.grid(
            row=6,
            column=0,
            sticky="ew",
            padx=20,
            pady=10
        )

        # Máximo de iteraciones
        frame, self.entrada_iteraciones = crear_campo(
            tarjeta,
            "Máximo de iteraciones",
            valor_inicial="100"
        )

        frame.grid(
            row=6,
            column=1,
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
            row=7,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=20,
            pady=20
        )

        crear_boton(
            botones,
            "Calcular raíz",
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

        datos = [
            ("Raíz aproximada", COLORES["exito"]),
            ("Iteraciones", COLORES["acento"]),
            ("Valor de f(p)", COLORES["advertencia"])
        ]

        self.etiquetas_resultados = []

        for i, (titulo, color) in enumerate(datos):

            tarjeta, etiqueta = crear_tarjeta_resultado(
                contenedor,
                titulo,
                "---",
                color
            )

            tarjeta.grid(
                row=0,
                column=i,
                sticky="nsew",
                padx=5
            )

            self.etiquetas_resultados.append(etiqueta)

        self.etiqueta_estado = ctk.CTkLabel(
            contenedor,
            text="",
            font=FUENTES["normal"],
            wraplength=700
        )

        self.etiqueta_estado.grid(
            row=1,
            column=0,
            columnspan=3,
            sticky="w",
            padx=10,
            pady=10
        )


    def crear_procedimiento(self):

        tarjeta = crear_tarjeta(self)

        tarjeta.grid(
            row=3,
            column=0,
            sticky="ew",
            padx=25,
            pady=10
        )

        ctk.CTkLabel(
            tarjeta,
            text="Tabla de iteraciones",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"]
        ).pack(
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
            text="Procedimiento matemático",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"]
        ).pack(
            anchor="w",
            padx=20,
            pady=10
        )

        self.texto_procedimiento = ctk.CTkTextbox(
            tarjeta,
            height=250,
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


    def crear_graficas(self):

        tarjeta = crear_tarjeta(self)

        tarjeta.grid(
            row=4,
            column=0,
            sticky="ew",
            padx=25,
            pady=(10, 25)
        )

        ctk.CTkLabel(
            tarjeta,
            text="Visualización gráfica",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"]
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        controles = ctk.CTkFrame(
            tarjeta,
            fg_color="transparent"
        )

        controles.pack(
            fill="x",
            padx=20,
            pady=10
        )

        self.boton_anterior = crear_boton(
            controles,
            "Anterior",
            lambda: self.mover_iteracion(-1),
            ancho=100
        )

        self.boton_anterior.pack(
            side="left",
            padx=5
        )

        self.etiqueta_iteracion = ctk.CTkLabel(
            controles,
            text="Iteración: ---",
            font=FUENTES["normal"],
            text_color=COLORES["texto"]
        )

        self.etiqueta_iteracion.pack(
            side="left",
            expand=True
        )

        self.boton_siguiente = crear_boton(
            controles,
            "Siguiente",
            lambda: self.mover_iteracion(1),
            ancho=100
        )

        self.boton_siguiente.pack(
            side="right",
            padx=5
        )

        self.panel_raices = PanelGrafica(tarjeta)

        self.panel_raices.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        ctk.CTkLabel(
            tarjeta,
            text="Gráfica de convergencia",
            font=FUENTES["encabezado"],
            text_color=COLORES["texto"]
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        self.panel_convergencia = PanelGrafica(tarjeta)

        self.panel_convergencia.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(10, 20)
        )


    def cambiar_metodo(self, valor=None):

        metodo = self.metodo.get()

        # Eliminar los parámetros anteriores
        for widget in self.frame_parametros.winfo_children():

            widget.destroy()

        self.entradas_parametros = {}

        if metodo == "Newton-Raphson":

            parametros = [
                ("p0", "Aproximación inicial p₀")
            ]

            descripcion = (
                "Utiliza la derivada de la función "
                "y rectas tangentes para aproximarse "
                "a una raíz."
            )

        elif metodo == "Secante":

            parametros = [
                ("p0", "Aproximación inicial p₀"),
                ("p1", "Aproximación inicial p₁")
            ]

            descripcion = (
                "Utiliza dos aproximaciones iniciales "
                "y rectas secantes, sin calcular derivadas."
            )

        else:

            parametros = [
                ("a", "Extremo inferior a"),
                ("b", "Extremo superior b")
            ]

            if metodo == "Bisección":

                descripcion = (
                    "Divide sucesivamente un intervalo "
                    "que presenta un cambio de signo."
                )

            else:

                descripcion = (
                    "Utiliza una recta secante y conserva "
                    "un intervalo con cambio de signo."
                )

        self.descripcion_metodo.configure(
            text=descripcion
        )

        # Crear los campos correspondientes
        for i, (clave, etiqueta) in enumerate(parametros):

            frame, entrada = crear_campo(
                self.frame_parametros,
                etiqueta
            )

            frame.grid(
                row=0,
                column=i,
                sticky="ew",
                padx=10,
                pady=5
            )

            self.entradas_parametros[clave] = entrada

        self.configurar_tabla()

        self.reiniciar_resultados()


    def configurar_tabla(self):

        for widget in self.frame_tabla.winfo_children():

            widget.destroy()

        metodo = self.metodo.get()

        if metodo == "Bisección":

            self.columnas = [
                ("Iteración", "iteracion"),
                ("a", "a"),
                ("b", "b"),
                ("f(a)", "fa"),
                ("f(b)", "fb"),
                ("p", "p"),
                ("f(p)", "fp"),
                ("Cota error", "cota_error"),
                ("Error absoluto", "error_absoluto"),
                ("Error relativo", "error_relativo"),
                ("Error %", "error_porcentual")
            ]

        elif metodo == "Newton-Raphson":

            self.columnas = [
                ("Iteración", "iteracion"),
                ("p anterior", "p_anterior"),
                ("f(p anterior)", "f_p_anterior"),
                ("f'(p anterior)", "derivada_p_anterior"),
                ("p", "p"),
                ("f(p)", "fp"),
                ("Error absoluto", "error_absoluto"),
                ("Error relativo", "error_relativo"),
                ("Error %", "error_porcentual")
            ]

        elif metodo == "Secante":

            self.columnas = [
                ("Iteración", "iteracion"),
                ("p0", "p0"),
                ("p1", "p1"),
                ("f(p0)", "f0"),
                ("f(p1)", "f1"),
                ("p", "p"),
                ("f(p)", "fp"),
                ("Error absoluto", "error_absoluto"),
                ("Error relativo", "error_relativo"),
                ("Error %", "error_porcentual")
            ]

        else:

            self.columnas = [
                ("Iteración", "iteracion"),
                ("a", "a"),
                ("b", "b"),
                ("f(a)", "fa"),
                ("f(b)", "fb"),
                ("p", "p"),
                ("f(p)", "fp"),
                ("Error absoluto", "error_absoluto"),
                ("Error relativo", "error_relativo"),
                ("Error %", "error_porcentual")
            ]

        nombres = tuple(
            nombre for nombre, clave in self.columnas
        )

        contenedor, self.tabla = crear_tabla(
            self.frame_tabla,
            nombres,
            altura=8
        )

        contenedor.pack(
            fill="both",
            expand=True
        )

        self.tabla.bind(
            "<<TreeviewSelect>>",
            self.seleccionar_fila
        )


    def calcular(self):

        self.reiniciar_resultados()

        try:

            funcion = self.entrada_funcion.get().strip()

            if not funcion:

                raise ValueError(
                    "Debes ingresar una función matemática."
                )

            tolerancia = validar_tolerancia(
                self.entrada_tolerancia.get()
            )

            max_iteraciones = validar_entero(
                self.entrada_iteraciones.get(),
                "Máximo de iteraciones",
                minimo=1
            )

            if max_iteraciones > 1000:

                raise ValueError(
                    "El máximo permitido es de 1000 iteraciones."
                )

            parametros = {
                clave: entrada.get()
                for clave, entrada
                in self.entradas_parametros.items()
            }

            metodo = self.metodo.get()

            if metodo == "Bisección":

                resultado = calcular_biseccion(
                    funcion,
                    parametros["a"],
                    parametros["b"],
                    tolerancia,
                    max_iteraciones
                )

            elif metodo == "Newton-Raphson":

                resultado = calcular_newton_raphson(
                    funcion,
                    parametros["p0"],
                    tolerancia,
                    max_iteraciones
                )

            elif metodo == "Secante":

                resultado = calcular_secante(
                    funcion,
                    parametros["p0"],
                    parametros["p1"],
                    tolerancia,
                    max_iteraciones
                )

            else:

                resultado = calcular_falsa_posicion(
                    funcion,
                    parametros["a"],
                    parametros["b"],
                    tolerancia,
                    max_iteraciones
                )

            self.resultado = resultado
            self.tolerancia_actual = tolerancia

            self.mostrar_resultados()
            self.mostrar_tabla()

        except (ValueError, ArithmeticError) as error:

            self.reiniciar_resultados()

            messagebox.showerror(
                "Error en los datos",
                str(error),
                parent=self.winfo_toplevel()
            )

            return

        # Las gráficas se generan por separado
        try:

            self.iteracion_actual = max(
                1,
                len(self.resultado["pasos"])
            )

            self.actualizar_iteracion()

            figura = graficar_convergencia(
                self.resultado,
                self.tolerancia_actual
            )

            self.panel_convergencia.mostrar(figura)

        except Exception as error:

            messagebox.showwarning(
                "Error de visualización",
                "El cálculo fue realizado, pero no "
                f"se pudo generar una gráfica:\n{error}",
                parent=self.winfo_toplevel()
            )


    def mostrar_resultados(self):

        resultado = self.resultado

        self.etiquetas_resultados[0].configure(
            text=self.formatear(resultado["raiz"])
        )

        self.etiquetas_resultados[1].configure(
            text=str(resultado["iteraciones"])
        )

        self.etiquetas_resultados[2].configure(
            text=self.formatear(resultado["valor_funcion"])
        )

        convergencia = resultado["convergencia"]

        if convergencia:

            estado = "Convergencia alcanzada"
            color = COLORES["exito"]

        else:

            estado = "Convergencia no alcanzada"
            color = COLORES["advertencia"]

        mensaje = resultado.get("mensaje", "")

        self.etiqueta_estado.configure(
            text=f"{estado}. {mensaje}",
            text_color=color
        )


    def mostrar_tabla(self):

        filas = []

        for paso in self.resultado["pasos"]:

            fila = []

            for nombre, clave in self.columnas:

                valor = paso.get(clave)

                fila.append(
                    self.formatear(valor)
                )

            filas.append(fila)

        llenar_tabla(self.tabla, filas)


    def actualizar_iteracion(self):

        if self.resultado is None:

            return

        pasos = self.resultado["pasos"]
        total = len(pasos)

        if total == 0:

            self.etiqueta_iteracion.configure(
                text="Raíz inicial encontrada"
            )

            figura = graficar_raices(
                self.resultado,
                self.metodo.get()
            )

            self.panel_raices.mostrar(figura)

            self.mostrar_texto(
                "No se realizaron iteraciones.\n"
                + self.resultado.get("mensaje", "")
            )

            self.boton_anterior.configure(state="disabled")
            self.boton_siguiente.configure(state="disabled")

            return

        self.iteracion_actual = max(
            1,
            min(self.iteracion_actual, total)
        )

        self.etiqueta_iteracion.configure(
            text=f"Iteración {self.iteracion_actual} de {total}"
        )

        figura = graficar_raices(
            self.resultado,
            self.metodo.get(),
            self.iteracion_actual
        )

        self.panel_raices.mostrar(figura)

        self.generar_procedimiento()

        self.boton_anterior.configure(
            state=(
                "normal"
                if self.iteracion_actual > 1
                else "disabled"
            )
        )

        self.boton_siguiente.configure(
            state=(
                "normal"
                if self.iteracion_actual < total
                else "disabled"
            )
        )


    def mover_iteracion(self, direccion):

        if self.resultado is None:

            return

        self.iteracion_actual += direccion

        self.actualizar_iteracion()


    def seleccionar_fila(self, evento=None):

        if self.resultado is None:

            return

        seleccion = self.tabla.selection()

        if not seleccion:

            return

        indice = self.tabla.index(seleccion[0])

        self.iteracion_actual = indice + 1

        self.actualizar_iteracion()


    def generar_procedimiento(self):

        resultado = self.resultado

        paso = resultado["pasos"][
            self.iteracion_actual - 1
        ]

        metodo = self.metodo.get()

        texto = (
            f"MÉTODO: {metodo.upper()}\n"
            "----------------------------------------\n"
            f"Función: {resultado['funcion']}\n"
            f"Iteración: {self.iteracion_actual}\n\n"
        )

        if metodo == "Bisección":

            a = paso["a"]
            b = paso["b"]

            texto += (
                "FÓRMULA DE BISECCIÓN\n"
                "p = (a + b) / 2\n\n"
                f"p = ({a:.12g} + {b:.12g}) / 2\n"
            )

        elif metodo == "Newton-Raphson":

            anterior = paso["p_anterior"]
            f_anterior = paso["f_p_anterior"]
            derivada = paso["derivada_p_anterior"]

            texto += (
                f"Derivada: {resultado['derivada']}\n\n"
                "FÓRMULA DE NEWTON-RAPHSON\n"
                "p = p_anterior - f(p_anterior) / "
                "f'(p_anterior)\n\n"
                f"p = {anterior:.12g} - "
                f"({f_anterior:.12g}) / "
                f"({derivada:.12g})\n"
            )

        elif metodo == "Secante":

            p0 = paso["p0"]
            p1 = paso["p1"]
            f0 = paso["f0"]
            f1 = paso["f1"]

            texto += (
                "FÓRMULA DE LA SECANTE\n"
                "p = p1 - f(p1)(p1 - p0) / "
                "[f(p1) - f(p0)]\n\n"
                f"p = {p1:.12g} - "
                f"[({f1:.12g})"
                f"({p1:.12g} - {p0:.12g})] / "
                f"[({f1:.12g}) - ({f0:.12g})]\n"
            )

        else:

            a = paso["a"]
            b = paso["b"]
            fa = paso["fa"]
            fb = paso["fb"]

            texto += (
                "FÓRMULA DE FALSA POSICIÓN\n"
                "p = b - f(b)(b - a) / [f(b) - f(a)]\n\n"
                f"p = {b:.12g} - "
                f"[({fb:.12g})"
                f"({b:.12g} - {a:.12g})] / "
                f"[({fb:.12g}) - ({fa:.12g})]\n"
            )

        texto += (
            f"p = {paso['p']:.12g}\n\n"
            f"f(p) = {paso['fp']:.12g}\n\n"
            "ANÁLISIS DEL ERROR\n"
            "----------------------------------------\n"
        )

        absoluto = paso.get("error_absoluto")
        relativo = paso.get("error_relativo")
        porcentual = paso.get("error_porcentual")

        texto += (
            f"Error absoluto aproximado: "
            f"{self.formatear(absoluto)}\n"
            f"Error relativo aproximado: "
            f"{self.formatear(relativo)}\n"
            f"Error porcentual aproximado: "
            f"{self.formatear(porcentual)}"
            f"{'%' if porcentual is not None else ''}\n"
        )

        if metodo == "Bisección":

            texto += (
                "\nCota del error:\n"
                "E <= (b - a) / 2\n"
                f"E <= {self.formatear(paso.get('cota_error'))}\n"
            )

        texto += (
            f"\nTolerancia solicitada: "
            f"{self.tolerancia_actual:.12g}"
        )

        self.mostrar_texto(texto)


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


    def formatear(self, valor):

        if valor is None:

            return "---"

        if isinstance(valor, int):

            return str(valor)

        return f"{valor:.10g}"


    def reiniciar_resultados(self):

        self.resultado = None
        self.tolerancia_actual = None
        self.iteracion_actual = 1

        for etiqueta in self.etiquetas_resultados:

            etiqueta.configure(text="---")

        self.etiqueta_estado.configure(text="")

        self.etiqueta_iteracion.configure(
            text="Iteración: ---"
        )

        self.boton_anterior.configure(state="disabled")
        self.boton_siguiente.configure(state="disabled")

        if self.tabla is not None:

            limpiar_tabla(self.tabla)

        self.panel_raices.limpiar()
        self.panel_convergencia.limpiar()

        self.mostrar_texto(
            "Ingresa los datos y presiona "
            "'Calcular raíz' para visualizar "
            "el procedimiento matemático."
        )


    def limpiar(self):

        self.entrada_funcion.delete(0, "end")

        for entrada in self.entradas_parametros.values():

            entrada.delete(0, "end")

        self.entrada_tolerancia.delete(0, "end")
        self.entrada_tolerancia.insert(0, "0.00001")

        self.entrada_iteraciones.delete(0, "end")
        self.entrada_iteraciones.insert(0, "100")

        self.reiniciar_resultados()


    def cargar_ejemplo(self):

        self.limpiar()

        self.entrada_funcion.insert(
            0,
            "x^3 - x - 2"
        )

        metodo = self.metodo.get()

        if metodo == "Newton-Raphson":

            self.entradas_parametros["p0"].insert(
                0, "1.5"
            )

        elif metodo == "Secante":

            self.entradas_parametros["p0"].insert(
                0, "1"
            )

            self.entradas_parametros["p1"].insert(
                0, "2"
            )

        else:

            self.entradas_parametros["a"].insert(
                0, "1"
            )

            self.entradas_parametros["b"].insert(
                0, "2"
            )
