
suma_total = 0

print("Números del 10 al 150 de 5 en 5:")

for numero in range(10, 151, 5):
    print(numero, end=' ')
    suma_total += numero  

print("Suma total de todos los números:", suma_total)
