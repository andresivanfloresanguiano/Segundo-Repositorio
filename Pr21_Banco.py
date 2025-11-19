
monto = int(input("Ingrese el monto del cheque: "))

if monto < 0:
    print("El monto no puede ser negativo.")
else:
    print(f"\nDescomposición del monto: {monto}\n")

    denominaciones = [1000, 500, 200, 100, 50, 20, 10, 5, 2, 1]

    for valor in denominaciones:
        cantidad = monto // valor
        monto = monto % valor
        if cantidad > 0:
            tipo = "billetes" if valor >= 20 else "monedas"
            print(f"{cantidad} {tipo} de {valor}")
