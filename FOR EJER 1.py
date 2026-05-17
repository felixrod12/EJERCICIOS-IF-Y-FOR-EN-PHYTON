N = int(input("Introduce un numero entero N: "))
suma = 0

for i in range(1, N + 1):
    suma = suma + (i * i)

print(f"La suma de los cuadrados desde 1 hasta {N} es: {suma}")
