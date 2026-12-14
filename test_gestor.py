import random
import unittest
from datetime import date

from gestor import GestorTareas, Tarea


def tarea(i, p=2):
    return Tarea(i, f"Tarea {i}", p, date(2026, 12, 20))


def verificar_avl(n):
    if not n:
        return 0
    a, b = verificar_avl(n.izq), verificar_avl(n.der)
    assert abs(a - b) <= 1
    return 1 + max(a, b)


class Pruebas(unittest.TestCase):
    def setUp(self):
        self.g = GestorTareas()

    def test_insercion_y_orden_de_extraccion(self):
        for i, p in [(1, 1), (2, 3), (3, 2)]:
            self.g.agregar(tarea(i, p))
        self.assertEqual([self.g.completar_mas_urgente().id for _ in range(3)], [2, 3, 1])

    def test_eliminacion_mantiene_estructuras(self):
        ids = random.sample(range(1000), 200)
        for i in ids:
            self.g.agregar(tarea(i, random.randint(1, 3)))
        for i in ids[:100]:
            self.g.completar(i)
            verificar_avl(self.g.avl.raiz)
        h, clave = self.g.heap.datos, self.g.heap._clave
        for i in range(1, len(h)):
            self.assertLessEqual(clave(h[(i - 1) // 2]), clave(h[i]))
        self.assertEqual([t.id for t in self.g.avl.en_orden()], sorted(ids[100:]))

    def test_busqueda_en_indice(self):
        for i in range(10000):
            self.g.agregar(tarea(i))
        for i in random.sample(range(10000), 100):
            self.assertEqual(self.g.buscar(i).id, i)
        self.assertLessEqual(self.g.avl.raiz.altura, 19)  # O(log n)

    def test_equilibrio_con_secuencia_ordenada(self):
        for i in range(1, 8):
            self.g.agregar(tarea(i))
        self.assertEqual(self.g.avl.raiz.tarea.id, 4)
        self.assertEqual(self.g.avl.raiz.altura, 3)

    def test_id_repetido_y_actualizar(self):
        self.g.agregar(tarea(1, 1))
        self.g.agregar(tarea(2, 2))
        with self.assertRaises(ValueError):
            self.g.agregar(tarea(1))
        self.g.actualizar(tarea(1, 3))
        self.assertEqual(self.g.heap.ver_maximo().id, 1)


if __name__ == "__main__":
    unittest.main()
