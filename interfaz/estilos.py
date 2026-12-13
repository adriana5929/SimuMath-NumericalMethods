import customtkinter as ctk


# Configuración de colores
COLORES = {
    "fondo": "#F3F7FC",
    "menu": "#0B214A",
    "menu_text": "#FFFFFF",
    "menu_texto_secundario": "#C6D5EA",
    "menu_hover": "#173665",
    "tarjeta": "#FFFFFF",
    "principal": "#1D63E9",
    "principal_hover": "#1554CC",
    "acento": "#12A88A",
    "turquesa": "#12A88A",
    "texto": "#102A56",
    "texto_secundario": "#536987",
    "borde": "#D7E2F0",
    "entrada": "#FFFFFF",
    "exito": "#108A68",
    "error": "#C83C4A",
    "advertencia": "#A96800"
}


# Configuración de fuentes
FUENTES = {
    "titulo": ("Segoe UI", 30, "bold"),
    "subtitulo": ("Segoe UI", 22, "bold"),
    "encabezado": ("Segoe UI", 17, "bold"),
    "normal": ("Segoe UI", 14),
    "pequena": ("Segoe UI", 12),
    "boton": ("Segoe UI", 14, "bold"),
    "resultado": ("Segoe UI", 26, "bold"),
    "codigo": ("Consolas", 13),
    "procedimiento": ("Segoe UI", 13)
}


# Configuración de la ventana
ANCHO_VENTANA = 1250
ALTO_VENTANA = 800

ANCHO_MENU = 240

RADIO_BORDE = 12


def configurar_tema():
    """
    Configura la apariencia general
    de la aplicación.
    """

    ctk.set_appearance_mode("light")

    ctk.set_default_color_theme("blue")


