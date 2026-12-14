"""Interfaz gráfica: python app.py"""
import tkinter as tk
from datetime import date
from tkinter import messagebox, ttk

from gestor import PRIORIDADES, GestorTareas, Tarea

NOMBRES = {v: k for k, v in PRIORIDADES.items()}


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Gestor de tareas - Heap + AVL")
        self.geometry("900x650")
        self.gestor = GestorTareas()
        self.campos = {}

        form = ttk.Frame(self, padding=8)
        form.pack(fill="x")
        nombres = ["ID", "Descripción", "Prioridad", "Vence (AAAA-MM-DD)", "Categoría"]
        for col, nombre in enumerate(nombres):
            ttk.Label(form, text=nombre).grid(row=0, column=col, sticky="w")
            if nombre == "Prioridad":
                w = ttk.Combobox(form, values=list(PRIORIDADES), state="readonly", width=10)
                w.set("Media")
            else:
                w = ttk.Entry(form, width=30 if nombre == "Descripción" else 16)
            w.grid(row=1, column=col, padx=4)
            self.campos[nombre] = w

        botones = ttk.Frame(self, padding=8)
        botones.pack(fill="x")
        for texto, accion in [("Agregar", self.agregar), ("Actualizar", self.actualizar),
                              ("Buscar por ID", self.buscar), ("Completar por ID", self.completar),
                              ("Completar la más urgente", self.urgente),
                              ("Cargar ejemplo", self.ejemplo)]:
            ttk.Button(botones, text=texto, command=accion).pack(side="left", padx=3)

        self.aviso = ttk.Label(self, padding=8, font=("Segoe UI", 10, "bold"))
        self.aviso.pack(fill="x")

        columnas = ("ID", "Descripción", "Prioridad", "Vence", "Categoría")
        self.tabla = ttk.Treeview(self, columns=columnas, show="headings", height=8)
        for c in columnas:
            self.tabla.heading(c, text=c)
            self.tabla.column(c, width=300 if c == "Descripción" else 110)
        self.tabla.pack(fill="x", padx=8)

        ttk.Label(self, text="Árbol AVL (ID y factor de equilibrio)", padding=8).pack(anchor="w")
        self.lienzo = tk.Canvas(self, bg="white")
        self.lienzo.pack(fill="both", expand=True, padx=8, pady=8)
        self.lienzo.bind("<Configure>", lambda e: self.dibujar())

    def leer_id(self):
        return int(self.campos["ID"].get())

    def leer_tarea(self):
        descripcion = self.campos["Descripción"].get().strip()
        if not descripcion:
            raise ValueError("Escribe una descripción")
        return Tarea(self.leer_id(), descripcion, PRIORIDADES[self.campos["Prioridad"].get()],
                     date.fromisoformat(self.campos["Vence (AAAA-MM-DD)"].get()),
                     self.campos["Categoría"].get().strip() or "General")

    def ejecutar(self, funcion):
        try:
            self.aviso["text"] = funcion()
            self.refrescar()
        except ValueError as e:
            messagebox.showerror("Revisa los datos", str(e))

    def agregar(self):
        def f():
            self.gestor.agregar(self.leer_tarea())
            return "Tarea agregada"
        self.ejecutar(f)

    def actualizar(self):
        def f():
            self.gestor.actualizar(self.leer_tarea())
            return "Tarea actualizada"
        self.ejecutar(f)

    def buscar(self):
        def f():
            t = self.gestor.buscar(self.leer_id())
            if not t:
                return "No existe esa tarea"
            return f"Encontrada: {t.id} - {t.descripcion} ({NOMBRES[t.prioridad]}, {t.fecha})"
        self.ejecutar(f)

    def completar(self):
        def f():
            t = self.gestor.completar(self.leer_id())
            return f"Completada: {t.descripcion}" if t else "No existe esa tarea"
        self.ejecutar(f)

    def urgente(self):
        def f():
            t = self.gestor.completar_mas_urgente()
            return f"Completada: {t.descripcion}" if t else "No hay tareas"
        self.ejecutar(f)

    def ejemplo(self):
        for i, texto, p in [(101, "Estudiar para el examen", 3),
                            (102, "Comprar útiles escolares", 2),
                            (103, "Revisar correos electrónicos", 1)]:
            if not self.gestor.buscar(i):
                self.gestor.agregar(Tarea(i, texto, p, date.today()))
        self.aviso["text"] = "Ejemplo cargado"
        self.refrescar()

    def refrescar(self):
        self.tabla.delete(*self.tabla.get_children())
        # Orden de extracción (solo para mostrar; el heap no se modifica)
        for t in sorted(self.gestor.heap.datos, key=self.gestor.heap._clave):
            self.tabla.insert("", "end", values=(t.id, t.descripcion, NOMBRES[t.prioridad],
                                                 t.fecha, t.categoria))
        self.dibujar()

    def dibujar(self):
        self.lienzo.delete("all")

        def nodo(n, x, y, sep):
            for hijo, dx in ((n.izq, -sep), (n.der, sep)):
                if hijo:
                    self.lienzo.create_line(x, y, x + dx, y + 55)
                    nodo(hijo, x + dx, y + 55, sep / 2)
            factor = (n.izq.altura if n.izq else 0) - (n.der.altura if n.der else 0)
            self.lienzo.create_oval(x - 20, y - 20, x + 20, y + 20, fill="#cfe8ff")
            self.lienzo.create_text(x, y, text=f"{n.tarea.id}\n{factor:+d}", justify="center")

        if self.gestor.avl.raiz:
            ancho = self.lienzo.winfo_width()
            nodo(self.gestor.avl.raiz, ancho / 2, 25, ancho / 4)


if __name__ == "__main__":
    App().mainloop()
