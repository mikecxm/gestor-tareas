"""Max-heap de tareas, implementado a mano (sin heapq)."""


class MaxHeap:
    def __init__(self):
        self.datos = []
        self.posicion = {}  # id -> índice, para borrar en O(log n)

    @staticmethod
    def _clave(t):
        # Primero la prioridad; si empatan, la fecha más próxima y luego el menor ID
        return (-t.prioridad, t.fecha, t.id)

    def __len__(self):
        return len(self.datos)

    def insertar(self, tarea):
        self.datos.append(tarea)
        self.posicion[tarea.id] = len(self.datos) - 1
        self._subir(len(self.datos) - 1)

    def ver_maximo(self):
        return self.datos[0] if self.datos else None

    def extraer_maximo(self):
        return self.eliminar(self.datos[0].id) if self.datos else None

    def eliminar(self, id_tarea):
        i = self.posicion.pop(id_tarea, None)
        if i is None:
            return None
        eliminada = self.datos[i]
        ultima = self.datos.pop()
        if i < len(self.datos):
            self.datos[i] = ultima
            self.posicion[ultima.id] = i
            self._subir(i)
            self._bajar(self.posicion[ultima.id])
        return eliminada

    def _antes(self, i, j):
        return self._clave(self.datos[i]) < self._clave(self.datos[j])

    def _intercambiar(self, i, j):
        self.datos[i], self.datos[j] = self.datos[j], self.datos[i]
        self.posicion[self.datos[i].id] = i
        self.posicion[self.datos[j].id] = j

    def _subir(self, i):
        while i > 0 and self._antes(i, (i - 1) // 2):
            self._intercambiar(i, (i - 1) // 2)
            i = (i - 1) // 2

    def _bajar(self, i):
        n = len(self.datos)
        while True:
            mejor = i
            for h in (2 * i + 1, 2 * i + 2):
                if h < n and self._antes(h, mejor):
                    mejor = h
            if mejor == i:
                return
            self._intercambiar(i, mejor)
            i = mejor
