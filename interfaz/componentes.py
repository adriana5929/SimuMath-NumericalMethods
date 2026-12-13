import customtkinter as ctk

from interfaz.estilos import (
    COLORES,
    FUENTES,
    RADIO_BORDE
)

from tkinter import ttk

def crear_encabezado(padre, titulo, descripcion):
    """
    Crea el encabezado de una vista.
    """

    frame = ctk.CTkFrame(
        padre,
        fg_color="transparent"
    )

    ctk.CTkLabel(
        frame,
        text=titulo,
        font=FUENTES["titulo"],
        text_color=COLORES["texto"]
    ).pack(anchor="w")

    ctk.CTkLabel(
        frame,
        text=descripcion,
        font=FUENTES["normal"],
        text_color=COLORES["texto_secundario"],
        wraplength=700,
        justify="left"
    ).pack(anchor="w", pady=(5, 0))

    return frame


def crear_tarjeta(padre):
    """
    Crea un contenedor con el estilo
    general de las tarjetas.
    """

    return ctk.CTkFrame(
        padre,
        fg_color=COLORES["tarjeta"],
        corner_radius=RADIO_BORDE,
        border_width=1,
        border_color=COLORES["borde"]
    )


def crear_boton(
    padre,
    texto,
    comando,
    ancho=150
):
    """
    Crea un botón reutilizable.
    """

    return ctk.CTkButton(
        padre,
        text=texto,
        command=comando,
        width=ancho,
        height=42,
        corner_radius=8,
        font=FUENTES["boton"],
        fg_color=COLORES["principal"],
        hover_color=COLORES["principal_hover"],
        text_color=COLORES["texto"]
    )


def crear_campo(
    padre,
    etiqueta,
    placeholder="",
    valor_inicial=""
):
    """
    Crea una etiqueta y un campo de entrada.
    """

    frame = ctk.CTkFrame(
        padre,
        fg_color="transparent"
    )

    ctk.CTkLabel(
        frame,
        text=etiqueta,
        font=FUENTES["normal"],
        text_color=COLORES["texto"]
    ).pack(anchor="w", pady=(0, 5))

    entrada = ctk.CTkEntry(
        frame,
        placeholder_text=placeholder,
        height=40,
        corner_radius=8,
        font=FUENTES["normal"],
        fg_color=COLORES["entrada"],
        border_color=COLORES["borde"],
        text_color=COLORES["texto"]
    )

    entrada.pack(fill="x")

    if valor_inicial != "":

        entrada.insert(
            0,
            str(valor_inicial)
        )

    return frame, entrada


def crear_tarjeta_resultado(
    padre,
    titulo,
    valor,
    color=None
):
    """
    Crea una tarjeta para mostrar
    un resultado matemático.
    """

    if color is None:

        color = COLORES["acento"]

    tarjeta = crear_tarjeta(padre)

    ctk.CTkLabel(
        tarjeta,
        text=titulo,
        font=FUENTES["pequena"],
        text_color=COLORES["texto_secundario"]
    ).pack(
        anchor="w",
        padx=15,
        pady=(15, 5)
    )

    etiqueta_valor = ctk.CTkLabel(
        tarjeta,
        text=str(valor),
        font=FUENTES["resultado"],
        text_color=color
    )

    etiqueta_valor.pack(
        anchor="w",
        padx=15,
        pady=(0, 15)
    )

    return tarjeta, etiqueta_valor


def crear_tabla(padre, columnas, altura=6):

    contenedor = ctk.CTkFrame(
        padre,
        fg_color="transparent"
    )

    contenedor.grid_columnconfigure(0, weight=1)
    contenedor.grid_rowconfigure(0, weight=1)

    # Configurar apariencia de la tabla
    estilo = ttk.Style(padre)

    estilo.theme_use("clam")

    estilo.configure(
        "SimuMath.Treeview",
        background=COLORES["entrada"],
        foreground=COLORES["texto"],
        fieldbackground=COLORES["entrada"],
        borderwidth=0,
        rowheight=32,
        font=FUENTES["pequena"]
    )

    estilo.configure(
        "SimuMath.Treeview.Heading",
        background=COLORES["menu"],
        foreground="#FFFFFF",
        font=("Segoe UI", 12, "bold"),
        relief="flat"
    )

    estilo.map(
        "SimuMath.Treeview",
        background=[
            ("selected", COLORES["principal"])
        ],
        foreground=[
            ("selected", "#FFFFFF")
        ]
    )

    # Crear la tabla
    tabla = ttk.Treeview(
        contenedor,
        columns=columnas,
        show="headings",
        height=altura,
        style="SimuMath.Treeview"
    )

    tabla.tag_configure("fila_par", background="#FFFFFF", foreground=COLORES["texto"])
    tabla.tag_configure("fila_impar", background="#F3F7FC", foreground=COLORES["texto"])

    # Configurar columnas
    for columna in columnas:

        tabla.heading(
            columna,
            text=columna
        )

        tabla.column(
            columna,
            width=110,
            minwidth=70,
            anchor="center"
        )

    # Barra de desplazamiento vertical
    scroll_vertical = ttk.Scrollbar(
        contenedor,
        orient="vertical",
        command=tabla.yview
    )

    tabla.configure(
        yscrollcommand=scroll_vertical.set
    )

    # Barra de desplazamiento horizontal
    scroll_horizontal = ttk.Scrollbar(
        contenedor,
        orient="horizontal",
        command=tabla.xview
    )

    tabla.configure(
        xscrollcommand=scroll_horizontal.set
    )

    tabla.grid(
        row=0,
        column=0,
        sticky="nsew"
    )

    scroll_vertical.grid(
        row=0,
        column=1,
        sticky="ns"
    )

    scroll_horizontal.grid(
        row=1,
        column=0,
        sticky="ew"
    )

    return contenedor, tabla


def limpiar_tabla(tabla):

    for fila in tabla.get_children():

        tabla.delete(fila)


def llenar_tabla(tabla, filas):

    limpiar_tabla(tabla)

    for indice, fila in enumerate(filas):
        etiqueta = "fila_par" if indice % 2 == 0 else "fila_impar"
        tabla.insert("", "end", values=fila, tags=(etiqueta,))
        




def mostrar_procedimiento(textbox, texto):
    """Muestra el procedimiento con títulos y fórmulas resaltados."""
    textbox.configure(state="normal")
    textbox.delete("1.0", "end")
    textbox.insert("1.0", texto)

    area_texto = textbox._textbox
    area_texto.configure(font=("Segoe UI", 13), padx=16, pady=14, spacing1=2, spacing3=3)
    area_texto.tag_configure("seccion", foreground=COLORES["principal"],
                             font=("Segoe UI", 13, "bold"), spacing1=10, spacing3=4)
    area_texto.tag_configure("formula", foreground=COLORES["acento"],
                             font=("Consolas", 12))

    for numero, linea in enumerate(texto.splitlines(), start=1):
        limpia = linea.strip()
        if not limpia or set(limpia) <= {"-", "="}:
            continue
        inicio = f"{numero}.0"
        fin = f"{numero}.end"
        letras = [caracter for caracter in limpia if caracter.isalpha()]
        if letras and limpia == limpia.upper() and len(limpia) < 90:
            area_texto.tag_add("seccion", inicio, fin)
        elif " = " in limpia and len(limpia) < 150:
            area_texto.tag_add("formula", inicio, fin)

    textbox.configure(state="disabled")




