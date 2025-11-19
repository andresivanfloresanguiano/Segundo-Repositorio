
contador = 1
total = 0.0

while contador <= 4:
    precio = float(input("Ingrese el precio del artículo: "))
    total += precio
    contador += 1

if total > 500:
    descuento = total * 0.05
    total_final = total - descuento
    print(f"\nEl total es {total:}, se aplicó un descuento del 5% ).")
else:
    total_final = total
    print("\nEl total es, no se aplicó descuento.")

print("Total a pagar: ")
