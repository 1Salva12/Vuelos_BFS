class Nodo:
    def __init__(self, datos, padre=None):
        self.datos = datos
        self.padre = padre
        self.hijos = []

    def get_datos(self): return self.datos
    def get_padre(self): return self.padre
    def set_hijos(self, hijos): self.hijos = hijos
    
    def en_lista(self, lista_nodos):
        return any(self.datos == n.datos for n in lista_nodos)

def buscar_solucion_BFS(conexiones, estado_inicial, solucion):
    solucionado = False
    nodos_visitados = []
    nodos_frontera = []
    nodoInicial = Nodo(estado_inicial)
    nodos_frontera.append(nodoInicial)
    
    while (not solucionado) and len(nodos_frontera) != 0:
        nodo = nodos_frontera.pop(0)
        nodos_visitados.append(nodo)
        
        if nodo.get_datos() == solucion:
            solucionado = True
            return nodo
        else:
            dato_nodo = nodo.get_datos()
            lista_hijos = []
            # .get() evita errores si la ciudad no tiene salidas
            for un_hijo in conexiones.get(dato_nodo, []):
                hijo = Nodo(un_hijo, padre=nodo) # IMPORTANTE: pasamos el padre
                lista_hijos.append(hijo)
                if not hijo.en_lista(nodos_visitados) and not hijo.en_lista(nodos_frontera):
                    nodos_frontera.append(hijo)
            nodo.set_hijos(lista_hijos)
    return None