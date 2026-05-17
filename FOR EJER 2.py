numero = int(input("Introduce un numero para ver su tabla inversa: "))
print(f"\nTabla de multiplicar inversa de {numero}:")

# El paso -1 hace que el bucle vaya hacia atrás (10, 9, 8... hasta 1)
for i in range(10, 0, -1):
    print(f"{numero} x {i} = {numero * i}")
