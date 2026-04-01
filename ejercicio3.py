"""
Descripción: Ejercicio 3 - Cajero de Productos
Autor: Jesús David Jimenez Martinez
"""
total = 0
cantidad = int(input("¿Cuántos productos desea comprar?: "))

for i in range(1, cantidad + 1):

    precio = float(input(f"Ingrese el precio del producto {i}: "))

    if precio > 100000:
        descuento = precio * 0.10
        precio_final = precio - descuento
        print("Precio con descuento:", precio_final)

    else:

        precio_final = precio
        print("Precio sin descuento:", precio_final)

    total += precio_final

print("Total a pagar:", total)

 