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
            actual = nodo_solucion
            while actual is not None:
                camino.append(actual.get_datos())
                actual = actual.get_padre()
            camino.reverse()
            resultado = camino

    ciudades = sorted(list(conexiones.keys()))

    # AQUÍ ESTÁ LA CORRECCIÓN DE TU RENDER:
    return render(request, 'index.html', {
        'ciudades': ciudades,
        'resultado': resultado,
        'inicio_sel': inicio_sel,
        'destino_sel': destino_sel
    })