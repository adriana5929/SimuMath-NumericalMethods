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
        background=COLORES["borde"],
        foreground=COLORES["texto"],
        font=("Segoe UI", 12, "bold"),
        relief="flat"
    )

    estilo.map(
        "SimuMath.Treeview",
        background=[
            ("selected", COLORES["principal"])
        ],
        foreground=[
            ("selected", COLORES["texto"])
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

    for fila in filas:

        tabla.insert(
            "",
            "end",
            values=fila
        )
        