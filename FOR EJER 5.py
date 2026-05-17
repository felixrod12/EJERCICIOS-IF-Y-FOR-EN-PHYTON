base = int(input("Introduce la base: "))
exponente = int(input("Introduce el exponente (entero positivo o cero): "))

if exponente < 0:
    print("Este programa solo calcula exponentes mayores o iguales a cero.")
else:
    resultado = 1
    for i in range(exponente):
        resultado = resultado * base
    print(f"{base} elevado a la {exponente} es: {resultado}")
