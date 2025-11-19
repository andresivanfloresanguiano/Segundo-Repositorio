
N = int(input("Ingresa un número N para los pares: "))
X = int(input("Ingresa un número X para los nones: "))

print("Números pares del 2 al", N, ":")
for i in range(2, N + 1, 2):
    print(i, end=' ')
print()  

print("Números nones del 1 al", X, ":")
for i in range(1, X + 1, 2):
    print(i, end=' ')
print()  
