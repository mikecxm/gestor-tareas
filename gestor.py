"""Une el heap y el AVL: toda operación mantiene las dos estructuras iguales."""
from dataclasses import dataclass
from datetime import date

from avl import ArbolAVL
from heap import MaxHeap

PRIORIDADES = {"Baja": 1, "Media": 2, "Alta": 3}


@dataclass
class Tarea:
    id: int
    descripcion: str
    prioridad: int
    fecha: date
    categoria: str = "General"


class GestorTareas:
    def __init__(self):
        self.heap = MaxHeap()
        self.avl = ArbolAVL()

    def agregar(self, tarea):
        self.avl.insertar(tarea)  # falla aquí si el ID está repetido
        self.heap.insertar(tarea)

    def buscar(self, id_tarea):
        return self.avl.buscar(id_tarea)

    def completar(self, id_tarea):
        tarea = self.heap.eliminar(id_tarea)
        if tarea:
            self.avl.eliminar(id_tarea)
        return tarea

    def completar_mas_urgente(self):
        tarea = self.heap.ver_maximo()
        return self.completar(tarea.id) if tarea else None

    def actualizar(self, tarea):
        if not self.completar(tarea.id):
            raise ValueError("No existe una tarea con ese ID")
        self.agregar(tarea)
