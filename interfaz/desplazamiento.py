import tkinter as tk

import customtkinter as ctk


class Desplazable(ctk.CTkScrollableFrame):
    """Marco desplazable con acumulación de eventos del panel táctil."""

    def __init__(self, *args, **kwargs):
        self._enlace_tactil = None
        self._raiz_tactil = None
        self._desplazamiento_pendiente = 0.0
        super().__init__(*args, **kwargs)
        self._desplazamiento_tactil_pendiente = 0.0
        version_tk = tuple(int(parte) for parte in self.tk.call("package", "provide", "Tk").split(".")[:2])
        if version_tk >= (9, 0):
            self._raiz_tactil = self.winfo_toplevel()
            self._enlace_tactil = self._raiz_tactil.bind_all(
                "<TouchpadScroll>", self._desplazar_panel_tactil, add="+"
            )

    def destroy(self):
        if self._enlace_tactil and self._raiz_tactil:
            try:
                self._raiz_tactil._unbind(
                    ("bind", "all", "<TouchpadScroll>"), self._enlace_tactil
                )
            except tk.TclError:
                pass
            self._enlace_tactil = None
            self._raiz_tactil = None
        super().destroy()

    def _mouse_wheel_all(self, event):
        # CustomTkinter registra este método con bind_all en Windows.
        # Respeta su control de foco y acumula los deltas pequeños del panel táctil.
        if not self._check_if_valid_scroll(event.widget):
            return None
        if self._parent_canvas.yview() == (0.0, 1.0):
            return "break"

        self._desplazamiento_pendiente += -event.delta / 6.0
        unidades = int(self._desplazamiento_pendiente)
        if unidades:
            self._parent_canvas.yview_scroll(unidades, "units")
            self._desplazamiento_pendiente -= unidades
        return "break"

    def _desplazar_panel_tactil(self, event):
        """Maneja el evento de alta resolución de Tk 9 en Windows."""
        if not self._check_if_valid_scroll(event.widget):
            return None

        try:
            _, delta_y = self.tk.splitlist(
                self.tk.call("tk::PreciseScrollDeltas", event.delta)
            )
            delta_y = int(delta_y)
        except (tk.TclError, ValueError, TypeError):
            return "break"

        escala = float(self.tk.call("tk", "scaling"))
        self._desplazamiento_tactil_pendiente += -delta_y * escala * 0.75
        unidades = int(self._desplazamiento_tactil_pendiente)
        if unidades:
            self._parent_canvas.yview_scroll(unidades, "units")
            self._desplazamiento_tactil_pendiente -= unidades
        return "break"


