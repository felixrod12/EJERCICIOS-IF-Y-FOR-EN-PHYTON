N = int(input("Introduce un numero entero positivo: "))

if N <= 0:
    print("Por favor, introduce un numero mayor que 0.")
else:
    contadorDivisores = 0
    print(f"Los divisores de {N} son: ", end="")
    
    for i in range(1, N + 1):
        if N % i == 0:
            print(i, end=" ")
            contadorDivisores += 1
    print()
    
    if contadorDivisores == 2:
        print(f"El numero {N} es un numero PRIMO.")
    else:
        print(f"El numero {N} NO es un numero primo.")
