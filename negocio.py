from datos import obtener_tasas, obtener_videojuegos, obtener_vehiculos

def convertir_moneda(cantidad, origen, destino):
    tasas = obtener_tasas()
    if origen not in tasas or destino not in tasas: return None
    return cantidad * (tasas[destino] / tasas[origen])

def filtrar_videojuegos_por_categoria(cat):
    return [j["titulo"] for j in obtener_videojuegos() if j["categoria"].lower() == cat.lower()]

def buscar_vehiculo_por_patente(pat):
    for v in obtener_vehiculos():
        if v["patente"] == pat.upper().strip(): return v
    return None