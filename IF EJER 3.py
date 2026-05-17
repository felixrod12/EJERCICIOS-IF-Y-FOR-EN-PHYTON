A = int(input("Introduce el primer numero (A): "))
B = int(input("Introduce el segundo numero (B): "))
C = int(input("Introduce el tercer numero (C): "))

if A > B:
    if A > C:
        print(f"El mayor es: {A}")
    else:
        print(f"El mayor es: {C}")
else:
    if B > C:
        print(f"El mayor es: {B}")
    else:
        print(f"El mayor es: {C}")
