# Gestor de tareas con Heap y Árbol AVL

## Requisitos
Python 3.10 o superior (Tkinter viene incluido en el instalador de Windows). No hay librerías externas.

## Ejecutar
En PowerShell, dentro de la carpeta del proyecto:

    python app.py

## Pruebas

    python -m unittest -v

## Archivos
Archivo | Contenido |
heap.py | Max-heap (cola de prioridad) |
avl.py | Árbol AVL (índice por ID) |
gestor.py | Mantiene ambas estructuras sincronizadas |
app.py | Interfaz gráfica y dibujo del árbol |
test_gestor.py | Casos de prueba |

## Complejidad
Operación | Costo |
Agregar, completar, actualizar | O(log n) |
Buscar por ID | O(log n) |
Ver la más urgente | O(1) |

La tabla de la interfaz ordena una copia para mostrarla (O(n log n)); no modifica el heap.
El diccionario `posicion` del heap permite borrar cualquier tarea sin recorrerlo.

## Integrante
Miguel Ángel Romero Cambindo