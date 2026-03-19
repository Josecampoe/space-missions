# Space Mission Queue — Singly Linked List

Taller de Estructuras de Datos implementando una **lista simple enlazada** en Python con interfaz gráfica (tkinter).

## Caso de estudio
Una agencia espacial gestiona una cola de misiones pendientes de lanzamiento. Cada misión es un nodo que apunta manualmente al siguiente.

## Estructura
```
space-missions/
├── src/
│   ├── __init__.py
│   ├── Node.py
│   ├── LinkedList.py
│   └── main.py
├── .gitignore
└── README.md
```

## Ejecutar
```bash
python src/main.py
```

## Operaciones implementadas
- `append()` — agrega al final recorriendo nodo a nodo
- `prepend()` — agrega al inicio en O(1)
- `delete()` — elimina re-enlazando punteros manualmente
- `search()` — busca recorriendo nodo a nodo
- `update_status()` — actualiza el estado de una misión
- `size()` — cuenta nodos manualmente sin len()
- `is_empty()` — verifica si la lista está vacía

> Ninguna operación usa métodos built-in del lenguaje. Todo es recorrido manual con punteros `.next`.