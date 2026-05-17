N = int(input("Introduce un numero entero positivo: "))

if N < 0:
    print("El factorial no esta definido para numeros negativos.")
else:
    factorial = 1
    for i in range(1, N + 1):
        factorial = factorial * i
    print(f"El factorial de {N} ({N}!) es: {factorial}")
