A = int(input("Introduce el primer numero (A): "))
B = int(input("Introduce el segundo numero (B): "))

if A > B:
    print(f"El mayor es: {A}")
else:
    if B > A:
        print(f"El mayor es: {B}")
    else:
        print("Ambos numeros son iguales.")
