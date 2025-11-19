#CBTIS 89
# Andres Ivan Flores Anguiano
# 3 B Programacion
# Programa que realiza operaciones basicas con dos numeros

num1 = float(input("Introduce el primer número: "))
num2 = float(input("Introduce el segundo número: "))
print("Por favor, introduce valores numéricos válidos.")

print("\nSelecciona la operación que deseas realizar:")
print("1. Suma")
print("2. Resta")
print("3. Multiplicación")
print("4. División")

opcion = input("Ingresa el número de la operación (1-4): ")
if opcion == '1':
        resultado = num1 + num2
        operacion = "suma"
elif opcion == '2':
        resultado = num1 - num2
        operacion = "resta"
elif opcion == '3':
        resultado = num1 * num2
        operacion = "multiplicación"
elif opcion == '4':
        if num2 == 0:
            print("Error: No se puede dividir entre cero.")

resultado = num1 / num2
operacion = "división"
print("Opción no válida.")
print(f"\nEl resultado de la {operacion} entre {num1} y {num2} es: {resultado}")