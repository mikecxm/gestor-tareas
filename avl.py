"""Árbol AVL que indexa tareas por ID."""


class Nodo:
    def __init__(self, tarea):
        self.tarea = tarea
        self.izq = None
        self.der = None
        self.altura = 1


def altura(n):
    return n.altura if n else 0


def _actualizar(n):
    n.altura = 1 + max(altura(n.izq), altura(n.der))


def _factor(n):
    return altura(n.izq) - altura(n.der)


def _rotar_derecha(y):
    x = y.izq
    y.izq, x.der = x.der, y
    _actualizar(y)
    _actualizar(x)
    return x


def _rotar_izquierda(x):
    y = x.der
    x.der, y.izq = y.izq, x
    _actualizar(x)
    _actualizar(y)
    return y


def _balancear(n):
    _actualizar(n)
    if _factor(n) > 1:
        if _factor(n.izq) < 0:  # caso izquierda-derecha
            n.izq = _rotar_izquierda(n.izq)
        return _rotar_derecha(n)
    if _factor(n) < -1:
        if _factor(n.der) > 0:  # caso derecha-izquierda
            n.der = _rotar_derecha(n.der)
        return _rotar_izquierda(n)
    return n


class ArbolAVL:
    def __init__(self):
        self.raiz = None

    def buscar(self, id_tarea):
        n = self.raiz
        while n:
            if id_tarea == n.tarea.id:
                return n.tarea
            n = n.izq if id_tarea < n.tarea.id else n.der
        return None

    def insertar(self, tarea):
        self.raiz = self._insertar(self.raiz, tarea)

    def _insertar(self, n, tarea):
        if not n:
            return Nodo(tarea)
        if tarea.id < n.tarea.id:
            n.izq = self._insertar(n.izq, tarea)
        elif tarea.id > n.tarea.id:
            n.der = self._insertar(n.der, tarea)
        else:
            raise ValueError("Ya existe una tarea con ese ID")
        return _balancear(n)

    def eliminar(self, id_tarea):
        self.raiz = self._eliminar(self.raiz, id_tarea)

    def _eliminar(self, n, id_tarea):
        if not n:
            return None
        if id_tarea < n.tarea.id:
            n.izq = self._eliminar(n.izq, id_tarea)
        elif id_tarea > n.tarea.id:
            n.der = self._eliminar(n.der, id_tarea)
        else:
            if not n.izq:
                return n.der
            if not n.der:
                return n.izq
            sucesor = n.der
            while sucesor.izq:
                sucesor = sucesor.izq
            n.tarea = sucesor.tarea
            n.der = self._eliminar(n.der, sucesor.tarea.id)
        return _balancear(n)

    def en_orden(self):
        def recorrer(n):
            if n:
                yield from recorrer(n.izq)
                yield n.tarea
                yield from recorrer(n.der)
        return list(recorrer(self.raiz))
