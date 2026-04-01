"""
Descripción: Ejercicio 2: Números Pares e Impares
Autor: Jesús David Jimenez Martinez
"""
n = int(input("Ingresa un número entero positivo: "))
pares = 0
impares = 0
 
for num in range(1, n + 1):
    if num % 2 == 0:
        print(f"{num} es par")
        pares += 1
    else:
        print(f"{num} es impar")
        impares += 1
 
print(f"\nTotal números pares: {pares}")
print(f"Total números impares: {impares}")

