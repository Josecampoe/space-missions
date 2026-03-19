import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import tkinter as tk
from tkinter import ttk
from LinkedList import LinkedList


BG       = "#0F1117"
SURFACE  = "#1A1D27"
SURFACE2 = "#222536"
BORDER   = "#2E3250"
ACCENT   = "#6C63FF"
ACCENT2  = "#A89CFF"
TEXT     = "#E8E8F0"
TEXT2    = "#8B8FA8"
GREEN    = "#10B981"
YELLOW   = "#F59E0B"
RED      = "#EF4444"
BLUE     = "#3B82F6"
WHITE    = "#FFFFFF"

STATUS_COLORS = {
    "scheduled": BLUE,
    "delayed":   YELLOW,
    "ready":     GREEN,
}


class RoundedButton(tk.Canvas):

    def __init__(self, parent, text, command, color=ACCENT,
                 text_color=WHITE, width=140, height=36, radius=10, **kw):
        super().__init__(parent, width=width, height=height,
                         bg=SURFACE, highlightthickness=0, **kw)
        self.command    = command
        self.color      = color
        self.hover_col  = self._lighten(color)
        self.text_str   = text
        self.radius     = radius
        self.w          = width
        self.h          = height
        self.text_color = text_color
        self._draw(self.color)
        self.bind("<Enter>",    lambda e: self._draw(self.hover_col))
        self.bind("<Leave>",    lambda e: self._draw(self.color))
        self.bind("<Button-1>", lambda e: self._click())

    def _lighten(self, hex_color):
        r = min(255, int(hex_color[1:3], 16) + 30)
        g = min(255, int(hex_color[3:5], 16) + 30)
        b = min(255, int(hex_color[5:7], 16) + 30)
        return f"#{r:02x}{g:02x}{b:02x}"

    def _draw(self, color):
        self.delete("all")
        r = self.radius
        w, h = self.w, self.h
        self.create_polygon(
            r, 0, w - r, 0, w, r, w, h - r,
            w - r, h, r, h, 0, h - r, 0, r,
            smooth=True, fill=color, outline=""
        )
        self.create_text(w // 2, h // 2, text=self.text_str,
                         fill=self.text_color,
                         font=("Segoe UI", 10, "bold"))

    def _click(self):
        self._draw(self._lighten(self._lighten(self.color)))
        self.after(100, lambda: self._draw(self.color))
        if self.command:
            self.command()


class StyledEntry(tk.Frame):

    def __init__(self, parent, placeholder="", **kw):
        super().__init__(parent, bg=SURFACE2,
                         highlightbackground=BORDER,
                         highlightthickness=1, bd=0)
        self.entry = tk.Entry(
            self, bg=SURFACE2, fg=TEXT,
            insertbackground=TEXT,
            relief="flat", font=("Segoe UI", 11), bd=6, **kw
        )
        self.entry.pack(fill="x")
        self.placeholder = placeholder
        self._set_placeholder()
        self.entry.bind("<FocusIn>",  self._clear_placeholder)
        self.entry.bind("<FocusOut>", self._set_placeholder)
        self.bind("<Enter>", lambda e: self.config(highlightbackground=ACCENT2))
        self.bind("<Leave>", lambda e: self.config(highlightbackground=BORDER))

    def _set_placeholder(self, *_):
        if not self.entry.get():
            self.entry.insert(0, self.placeholder)
            self.entry.config(fg=TEXT2)

    def _clear_placeholder(self, *_):
        if self.entry.get() == self.placeholder:
            self.entry.delete(0, "end")
            self.entry.config(fg=TEXT)

    def get(self):
        val = self.entry.get()
        return "" if val == self.placeholder else val

    def delete(self, a, b):
        self.entry.delete(a, b)

    def insert(self, idx, val):
        self.entry.insert(idx, val)
        self.entry.config(fg=TEXT)


class SpaceMissionApp(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("Space Mission Queue — Linked List")
        self.geometry("1100x720")
        self.minsize(900, 600)
        self.configure(bg=BG)
        self.queue = LinkedList()
        self._seed()
        self._build_ui()
        self.render_queue()

    def _seed(self):
        self.queue.append("Artemis IV", "Moon",      4, "scheduled")
        self.queue.append("Ares-1",     "Mars",      6, "delayed")
        self.queue.append("Voyager-X",  "Jupiter",   3, "scheduled")
        self.queue.append("Helios-2",   "Sun Orbit", 2, "ready")

    def _build_ui(self):
        self._build_header()
        content = tk.Frame(self, bg=BG)
        content.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        content.columnconfigure(0, weight=0, minsize=300)
        content.columnconfigure(1, weight=1)
        content.rowconfigure(0, weight=1)
        self._build_left(content)
        self._build_right(content)

    def _build_header(self):
        hdr = tk.Frame(self, bg=SURFACE, height=64)
        hdr.pack(fill="x")
        hdr.pack_propagate(False)
        tk.Label(hdr, text="  SINGLY LINKED LIST  ",
                 bg=ACCENT, fg=WHITE,
                 font=("Segoe UI", 9, "bold"),
                 padx=8, pady=3).pack(side="left", padx=20, pady=18)
        tk.Label(hdr, text="Space Mission Queue",
                 bg=SURFACE, fg=TEXT,
                 font=("Segoe UI", 16, "bold")).pack(side="left", padx=10)
        self.counter_lbl = tk.Label(hdr, text="Nodos: 0",
                                    bg=SURFACE, fg=TEXT2,
                                    font=("Segoe UI", 11))
        self.counter_lbl.pack(side="right", padx=24)

    def _build_left(self, parent):
        left = tk.Frame(parent, bg=BG)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 16), pady=16)

        self._panel(left, "Nueva mision").pack(fill="x", pady=(0, 12))
        add_frame = self._last_panel

        self._label(add_frame, "Nombre de mision")
        self.e_name = StyledEntry(add_frame, placeholder="Ej: Ares-1")
        self.e_name.pack(fill="x", pady=(2, 10))

        self._label(add_frame, "Destino")
        self.e_dest = StyledEntry(add_frame, placeholder="Ej: Mars")
        self.e_dest.pack(fill="x", pady=(2, 10))

        row = tk.Frame(add_frame, bg=SURFACE)
        row.pack(fill="x", pady=(0, 10))

        crew_col = tk.Frame(row, bg=SURFACE)
        crew_col.pack(side="left", fill="x", expand=True, padx=(0, 8))
        self._label(crew_col, "Tripulacion")
        self.e_crew = StyledEntry(crew_col, placeholder="4")
        self.e_crew.pack(fill="x", pady=(2, 0))

        stat_col = tk.Frame(row, bg=SURFACE)
        stat_col.pack(side="left", fill="x", expand=True)
        self._label(stat_col, "Estado")
        self.stat_var = tk.StringVar(value="scheduled")
        opt = tk.OptionMenu(stat_col, self.stat_var, "scheduled", "delayed", "ready")
        opt.config(bg=SURFACE2, fg=TEXT, activebackground=ACCENT,
                   activeforeground=WHITE, font=("Segoe UI", 10),
                   relief="flat", highlightthickness=1,
                   highlightbackground=BORDER, width=12)
        opt["menu"].config(bg=SURFACE2, fg=TEXT,
                           activebackground=ACCENT,
                           activeforeground=WHITE,
                           font=("Segoe UI", 10))
        opt.pack(fill="x", pady=(2, 0))

        btn_row = tk.Frame(add_frame, bg=SURFACE)
        btn_row.pack(fill="x", pady=(4, 0))
        RoundedButton(btn_row, "append()",  self._do_append,
                      color=ACCENT, width=132, height=36).pack(side="left", padx=(0, 8))
        RoundedButton(btn_row, "prepend()", self._do_prepend,
                      color="#4A5568", width=132, height=36).pack(side="left")

        self._panel(left, "Buscar / Eliminar").pack(fill="x", pady=(0, 12))
        se_frame = self._last_panel
        self._label(se_frame, "Nombre de mision")
        self.e_search = StyledEntry(se_frame, placeholder="Nombre exacto...")
        self.e_search.pack(fill="x", pady=(2, 10))
        se_btns = tk.Frame(se_frame, bg=SURFACE)
        se_btns.pack(fill="x")
        RoundedButton(se_btns, "search()", self._do_search,
                      color=BLUE, width=132, height=34).pack(side="left", padx=(0, 8))
        RoundedButton(se_btns, "delete()", self._do_delete,
                      color=RED, width=132, height=34).pack(side="left")

        self._panel(left, "Log de operaciones").pack(fill="both", expand=True)
        log_frame = self._last_panel
        log_container = tk.Frame(log_frame, bg="#0A0C13",
                                 highlightbackground=BORDER,
                                 highlightthickness=1)
        log_container.pack(fill="both", expand=True)
        self.log_text = tk.Text(
            log_container, bg="#0A0C13", fg=TEXT2,
            font=("Consolas", 10), relief="flat",
            state="disabled", wrap="word", bd=8,
            selectbackground=ACCENT
        )
        scrollbar = tk.Scrollbar(log_container, command=self.log_text.yview,
                                 bg=SURFACE2, troughcolor=SURFACE,
                                 bd=0, highlightthickness=0)
        self.log_text.config(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.log_text.pack(fill="both", expand=True)
        self.log_text.tag_config("ok",   foreground=GREEN)
        self.log_text.tag_config("err",  foreground=RED)
        self.log_text.tag_config("warn", foreground=YELLOW)
        self.log_text.tag_config("info", foreground=BLUE)
        self.log_text.tag_config("ts",   foreground=TEXT2)
        RoundedButton(log_frame, "Limpiar log", self._clear_log,
                      color=SURFACE2, text_color=TEXT2,
                      width=120, height=28).pack(anchor="e", pady=(6, 0))

    def _build_right(self, parent):
        right = tk.Frame(parent, bg=BG)
        right.grid(row=0, column=1, sticky="nsew", pady=16)
        right.rowconfigure(0, weight=1)
        right.columnconfigure(0, weight=1)
        panel_outer = tk.Frame(right, bg=SURFACE,
                               highlightbackground=BORDER,
                               highlightthickness=1)
        panel_outer.grid(row=0, column=0, sticky="nsew")
        title_row = tk.Frame(panel_outer, bg=SURFACE)
        title_row.pack(fill="x", padx=16, pady=(14, 8))
        tk.Label(title_row, text="Launch Queue",
                 bg=SURFACE, fg=TEXT,
                 font=("Segoe UI", 13, "bold")).pack(side="left")
        container = tk.Frame(panel_outer, bg=SURFACE)
        container.pack(fill="both", expand=True, padx=8, pady=(0, 8))
        self.canvas = tk.Canvas(container, bg=SURFACE, highlightthickness=0)
        vsb = tk.Scrollbar(container, orient="vertical",
                           command=self.canvas.yview,
                           bg=SURFACE2, troughcolor=SURFACE,
                           bd=0, highlightthickness=0)
        self.canvas.configure(yscrollcommand=vsb.set)
        vsb.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)
        self.queue_frame = tk.Frame(self.canvas, bg=SURFACE)
        self.canvas_window = self.canvas.create_window(
            (0, 0), window=self.queue_frame, anchor="nw")
        self.queue_frame.bind("<Configure>", self._on_frame_configure)
        self.canvas.bind("<Configure>",      self._on_canvas_configure)
        self.canvas.bind("<MouseWheel>",
                         lambda e: self.canvas.yview_scroll(
                             -1 * (e.delta // 120), "units"))

    def _panel(self, parent, title):
        outer = tk.Frame(parent, bg=SURFACE,
                         highlightbackground=BORDER,
                         highlightthickness=1)
        tk.Label(outer, text=title.upper(),
                 bg=SURFACE, fg=TEXT2,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=14, pady=(12, 4))
        tk.Frame(outer, bg=BORDER, height=1).pack(fill="x", padx=14, pady=(0, 10))
        inner = tk.Frame(outer, bg=SURFACE)
        inner.pack(fill="both", expand=True, padx=14, pady=(0, 14))
        self._last_panel = inner
        return outer

    def _label(self, parent, text):
        tk.Label(parent, text=text, bg=SURFACE, fg=TEXT2,
                 font=("Segoe UI", 9)).pack(anchor="w")

    def _on_frame_configure(self, *_):
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_canvas_configure(self, event):
        self.canvas.itemconfig(self.canvas_window, width=event.width)

    def _log(self, message, tag="info"):
        import datetime
        ts = datetime.datetime.now().strftime("%H:%M:%S")
        self.log_text.config(state="normal")
        self.log_text.insert("end", f"[{ts}] ", "ts")
        self.log_text.insert("end", f"{message}\n", tag)
        self.log_text.see("end")
        self.log_text.config(state="disabled")

    def _clear_log(self):
        self.log_text.config(state="normal")
        self.log_text.delete("1.0", "end")
        self.log_text.config(state="disabled")

    def _get_form(self):
        name     = self.e_name.get().strip()
        dest     = self.e_dest.get().strip()
        crew_raw = self.e_crew.get().strip()
        crew     = int(crew_raw) if crew_raw.isdigit() else 1
        stat     = self.stat_var.get()
        return name, dest, crew, stat

    def _do_append(self):
        name, dest, crew, stat = self._get_form()
        if not name or not dest:
            self._log("Nombre y destino son requeridos.", "warn")
            return
        self.queue.append(name, dest, crew, stat)
        self._log(f'append("{name}") → agregado al final.', "ok")
        self.render_queue()

    def _do_prepend(self):
        name, dest, crew, stat = self._get_form()
        if not name or not dest:
            self._log("Nombre y destino son requeridos.", "warn")
            return
        self.queue.prepend(name, dest, crew, stat)
        self._log(f'prepend("{name}") → agregado al inicio.', "ok")
        self.render_queue()

    def _do_delete(self):
        name = self.e_search.get().strip()
        if not name:
            self._log("Escribe el nombre a eliminar.", "warn")
            return
        ok = self.queue.delete(name)
        if ok:
            self._log(f'delete("{name}") → nodo eliminado.', "ok")
        else:
            self._log(f'delete("{name}") → no encontrado.', "err")
        self.render_queue()

    def _do_search(self):
        name = self.e_search.get().strip()
        if not name:
            self._log("Escribe el nombre a buscar.", "warn")
            return
        node = self.queue.search(name)
        if node:
            self._log(
                f'search("{name}") → dest={node.destination}, '
                f'crew={node.crew_size}, status={node.status}', "info"
            )
        else:
            self._log(f'search("{name}") → None.', "err")

    def _do_update_status(self, name, new_status):
        self.queue.update_status(name, new_status)
        self._log(f'updateStatus("{name}", "{new_status}")', "info")
        self.render_queue()

    def _do_inline_delete(self, name):
        self.queue.delete(name)
        self._log(f'delete("{name}") → eliminado desde la tarjeta.', "ok")
        self.render_queue()

    def render_queue(self):
        for widget in self.queue_frame.winfo_children():
            widget.destroy()
        self.counter_lbl.config(text=f"Nodos: {self.queue.size()}")
        if self.queue.is_empty():
            tk.Label(self.queue_frame,
                     text="Queue vacío — no hay misiones.",
                     bg=SURFACE, fg=TEXT2,
                     font=("Segoe UI", 12)).pack(pady=40)
            return
        missions = self.queue.to_dict_list()
        i = 0
        while i < len(missions):
            m = missions[i]
            self._build_card(self.queue_frame, m)
            if i < len(missions) - 1:
                self._build_arrow(self.queue_frame, missions[i + 1]["mission_name"])
            i = i + 1

    def _build_card(self, parent, m):
        status_color = STATUS_COLORS.get(m["status"], TEXT2)
        card = tk.Frame(parent, bg=SURFACE2,
                        highlightbackground=status_color,
                        highlightthickness=1)
        card.pack(fill="x", padx=8, pady=2)
        tk.Frame(card, bg=status_color, width=4).pack(side="left", fill="y")
        body = tk.Frame(card, bg=SURFACE2)
        body.pack(side="left", fill="both", expand=True, padx=12, pady=10)

        top_row = tk.Frame(body, bg=SURFACE2)
        top_row.pack(fill="x")
        tk.Label(top_row, text=f"#{m['position']}",
                 bg=SURFACE2, fg=TEXT2,
                 font=("Segoe UI", 10)).pack(side="left", padx=(0, 8))
        tk.Label(top_row, text=m["mission_name"],
                 bg=SURFACE2, fg=TEXT,
                 font=("Segoe UI", 13, "bold")).pack(side="left")
        tk.Label(top_row,
                 text=f"  {m['status'].upper()}  ",
                 bg=status_color, fg=WHITE,
                 font=("Segoe UI", 8, "bold"),
                 padx=6, pady=2).pack(side="right")

        meta_row = tk.Frame(body, bg=SURFACE2)
        meta_row.pack(fill="x", pady=(4, 6))
        tk.Label(meta_row, text=f"Destino: {m['destination']}",
                 bg=SURFACE2, fg=TEXT2,
                 font=("Segoe UI", 10)).pack(side="left", padx=(0, 20))
        tk.Label(meta_row, text=f"Tripulacion: {m['crew_size']}",
                 bg=SURFACE2, fg=TEXT2,
                 font=("Segoe UI", 10)).pack(side="left")

        next_text = m["next_name"] if m["next_name"] else "None"
        tk.Label(body, text=f"next  →  {next_text}",
                 bg=SURFACE2, fg=ACCENT2,
                 font=("Consolas", 9)).pack(anchor="w")

        act_row = tk.Frame(body, bg=SURFACE2)
        act_row.pack(fill="x", pady=(8, 0))
        status_var = tk.StringVar(value=m["status"])
        opt = tk.OptionMenu(
            act_row, status_var,
            "scheduled", "delayed", "ready",
            command=lambda val, n=m["mission_name"]: self._do_update_status(n, val)
        )
        opt.config(bg=SURFACE, fg=TEXT, activebackground=ACCENT,
                   activeforeground=WHITE, font=("Segoe UI", 9),
                   relief="flat", highlightthickness=1,
                   highlightbackground=BORDER, width=10)
        opt["menu"].config(bg=SURFACE, fg=TEXT,
                           activebackground=ACCENT,
                           activeforeground=WHITE,
                           font=("Segoe UI", 9))
        opt.pack(side="left", padx=(0, 8))
        RoundedButton(act_row, "delete()",
                      command=lambda n=m["mission_name"]: self._do_inline_delete(n),
                      color=RED, width=90, height=28).pack(side="left")

    def _build_arrow(self, parent, next_name):
        arrow_frame = tk.Frame(parent, bg=SURFACE)
        arrow_frame.pack(fill="x", padx=8)
        tk.Frame(arrow_frame, bg=ACCENT, width=2, height=12).pack(side="left", padx=(18, 0))
        tk.Label(arrow_frame, text=f"↓  apunta a: {next_name}",
                 bg=SURFACE, fg=ACCENT2,
                 font=("Consolas", 9)).pack(side="left", padx=6)


if __name__ == "__main__":
    app = SpaceMissionApp()
    app.mainloop()
