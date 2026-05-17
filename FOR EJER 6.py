sumaPares = 0
conteoImpares = 0

print("Por favor, introduce 10 numeros enteros:")
for i in range(1, 11):
    numero = int(input(f"Numero {i}: "))
    if numero % 2 == 0:
        sumaPares = sumaPares + numero
    else:
        conteoImpares += 1

print("\n--- Resultados ---")
print(f"Suma total de los numeros pares: {sumaPares}")
print(f"Cantidad de numeros impares ingresados: {conteoImpares}")
