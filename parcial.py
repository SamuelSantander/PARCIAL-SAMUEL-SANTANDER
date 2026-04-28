#Desarrollar un programa en Python que simule un sistema de compra de boletas para un cine. El sistema debe permitir a los usuarios seleccionar una película, elegir la cantidad de boletas y procesar la compra. Utiliza tuplas, listas y diccionarios para organizar la información. Usar funciones y excepciones.
#Samuel Alejandro Santander Vega
Tipos = ("2D", "3D", "IMAX")
peliculas = [
    {"nombre": "Donnie Darko", "precio": 10},
    {"nombre": "La Naranja Mecánica", "precio": 12},
    {"nombre": "Eterno Resplandor", "precio": 15}
]

print("--- CARTELERA DE CINE ---")
print(f"0. {peliculas[0]['nombre']} ($ {peliculas[0]['precio']})")
print(f"1. {peliculas[1]['nombre']} ($ {peliculas[1]['precio']})")
print(f"2. {peliculas[2]['nombre']} ($ {peliculas[2]['precio']})")

try:
    peli_num = int(input("\nElige el número de película: "))

    print(f"\nTipos: 0={Tipos[0]}, 1={Tipos[1]}, 2={Tipos[2]}")
    tipo_num = int(input("Elige el tipo: "))

    cantidad = int(input("¿Cuántas boletas deseas?: "))

    peli_elegida = peliculas[peli_num]
    nombre = peli_elegida["nombre"]
    precio_u = peli_elegida["precio"]
    formato = Tipos[tipo_num]
    total = precio_u * cantidad

    print("\n       TICKET DE COMPRA")
    print(f" PELÍCULA:  {nombre}")
    print(f" FORMATO:   {formato}")
    print(f" CANTIDAD:  {cantidad}")
    print(f" PRECIO U:  ${precio_u}")
    print("-" * 35)
    print(f" TOTAL:     ${total}")

except ValueError:
    print("\nError: Debes ingresar un número entero válido.")

except IndexError:
    print("\nError: El número seleccionado no existe en la lista o tipos.")

except Exception as e:
    print(f"\nOcurrió un error inesperado: {e}")

