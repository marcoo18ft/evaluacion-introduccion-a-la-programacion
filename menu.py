
from presentacion import ejecutar_conversor, ejecutar_tienda_videojuegos, ejecutar_registro_vehiculos

def menu_principal():
    while True:
        print("\n=====================================")
        print("         MENÚ DE EVALUACIÓN          ")
        print("=====================================")
        print("1. Ejecutar Pregunta 1 (Monedas)")
        print("2. Ejecutar Pregunta 2 (Videojuegos)")
        print("3. Ejecutar Pregunta 3 (Patentes)")
        print("4. Salir de la aplicación")
        print("=====================================")
        
        opcion = input("Seleccione una opción (1-4): ").strip()
        
        if opcion == "1":
            ejecutar_conversor()
        elif opcion == "2":
            ejecutar_tienda_videojuegos()
        elif opcion == "3":
            ejecutar_registro_vehiculos()
        elif opcion == "4":
            print("\nSaliendo de la aplicación.")
            break
        else:
            print("\nOpción no válida. Intente nuevamente.")

if __name__ == "__main__":
    menu_principal()