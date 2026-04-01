"""
Descripción: EJERCICIO 1 CALIFICACION DEL SALON.
Autor: Jesús David Jimenez Martinez
"""
estudiantes = int(input("¿Cuántos estudiantes hay en el salón? "))
aprobados = 0
reprobados = 0
 
for _ in range(estudiantes):
    calificacion = int(input("Ingresa la calificación del estudiante (0-100): "))
    if calificacion >= 60:
        aprobados += 1
    else:
        reprobados += 1
 
print(f"Estudiantes aprobados: {aprobados}")
print(f"Estudiantes reprobados: {reprobados}")

 