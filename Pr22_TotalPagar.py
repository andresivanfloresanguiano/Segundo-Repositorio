
print("Total a pagar por N artículos.")
print("================================\n")

N = int(input("Ingrese la cantidad de artículos: "))

if N <= 0:
    print("La cantidad debe ser mayor que cero.")
else:
    print("\nIngrese los precios:")
    print("---------------------\n")

    total = 0
    for i in range(N):
        precio = float(input(f"Artículo #{i + 1}: "))
        total += precio

    print(f"\nTotal a pagar es: {total}")
