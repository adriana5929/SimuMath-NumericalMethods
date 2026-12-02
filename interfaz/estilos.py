import customtkinter as ctk


# Configuración de colores
COLORES = {
    "fondo": "#0B1120",
    "menu": "#111827",
    "tarjeta": "#1E293B",
    "principal": "#2563EB",
    "principal_hover": "#1D4ED8",
    "acento": "#60A5FA",
    "texto": "#F8FAFC",
    "texto_secundario": "#94A3B8",
    "borde": "#334155",
    "entrada": "#0F172A",
    "exito": "#22C55E",
    "error": "#EF4444",
    "advertencia": "#F59E0B"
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
    "codigo": ("Consolas", 13)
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

    ctk.set_appearance_mode("dark")

    ctk.set_default_color_theme("blue")