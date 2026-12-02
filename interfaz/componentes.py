import customtkinter as ctk

from interfaz.estilos import (
    COLORES,
    FUENTES,
    RADIO_BORDE
)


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