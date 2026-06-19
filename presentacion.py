from negocio import convertir_moneda, filtrar_videojuegos_por_categoria, buscar_vehiculo_por_patente
from datos import obtener_tasas

def ejecutar_conversor():
    print("\n=== EJERCICIO 1: CONVERSOR ===")
    try:
        origen = input("Moneda origen (ej. CLP): ").upper().strip()
        destino = input("Moneda destino (ej. USD): ").upper().strip()
        cantidad = float(input(f"Cantidad en {origen}: "))
        res = convertir_moneda(cantidad, origen, destino)
        print(f"-> Resultado: {cantidad} {origen} = {res:.2f} {destino}" if res else "-> Monedas no válidas.")
    except ValueError:
        print("-> Error: Ingrese un número válido.")

def ejecutar_tienda_videojuegos():
    print("\n=== EJERCICIO 2: VIDEOJUEGOS ===")
    cat = input("Categoría a buscar: ").strip()
    titulos = filtrar_videojuegos_por_categoria(cat)
    if titulos:
        for t in titulos: print(f" - {t}")
    else:
        print("-> No se encontraron videojuegos.")

def ejecutar_registro_vehiculos():
    print("\n=== EJERCICIO 3: PATENTES ===")
    pat = input("Ingrese la patente: ").strip()
    v = buscar_vehiculo_por_patente(pat)
    print(f"\n Vehículo Encontrado: {v['marca']}" if v else "-> Patente no registrada.")