# CBTIS 89
# Programacion B
# Codigo que te descompone valores

nombre = input("Ingrese su nombre: ")
suma = 0

for i in range(1, 4):
    calificacion = float(input(f"Ingrese la calificación #{i}: "))
    suma += calificacion

promedio = suma / 3

if promedio >= 6:
    resultado = "APROBASTE"
else:
    resultado = "REPROBASTE"

print(f"\n{nombre}, tu promedio es de {promedio:.1f}, por lo tanto {resultado}.")
