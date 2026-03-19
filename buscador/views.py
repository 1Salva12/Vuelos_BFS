from django.shortcuts import render
from .utils import buscar_solucion_BFS

def vista_algoritmo(request):
    conexiones = {
        "Jiloyork": {"Celaya", "CDMX", "Queretaro"},
        "CDMX" : {"Jiloyork"},
        "Sonora" : {"Zacatecas", "Sinaloa"},
        "Guanajuato" : {"Aguascalientes" },
        "Oaxaca" : {"Queretaro"},
        "Sinaloa" : {"Celaya", "Sonora", "Jiloyork"},
        "Queretaro" : {"Monterrey"},
        "Celaya" : {"Jiloyork", "Sinaloa"},
        "Zacatecas" : {"Sonora", "Monterrey", "Queretaro"},
        "Monterrey" : {"Zacatecas", "Sinaloa"},
        "Tamaulipas" : {"Queretaro"},
        "Qeretaro" : { "Tamaulipas", "Zacatecas", "Sinaloa", "Jiloyork", "Oaxaca"}
    }

    resultado = None
    inicio_sel = None
    destino_sel = None

    if request.method == "POST":
        inicio_sel = request.POST.get('inicio')
        destino_sel = request.POST.get('destino')
        
        nodo_solucion = buscar_solucion_BFS(conexiones, inicio_sel, destino_sel)
        
        if nodo_solucion:
            camino = []
            nodo = nodo_solucion
            while nodo is not None:
                camino.append(nodo.get_datos())
                nodo = nodo.get_padre()
            camino.reverse()
            resultado = camino

    # Ordenar ciudades para el dropdown
    ciudades = sorted(list(conexiones.keys()))

    return render(request, 'index.html', {
        'ciudades': ciudades,
        'resultado': resultado,
        'inicio_sel': inicio_sel,
        'destino_sel': destino_sel
    })