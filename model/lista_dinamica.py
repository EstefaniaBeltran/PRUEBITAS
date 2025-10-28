class nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None
        
#maneja todos los nodos
class ListaDinamica:
    def __init__(self):
        self.cabeza = None  # Primer nodo
        self.tamaño = 0   
