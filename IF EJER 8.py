tipo = input("Introduce el tipo de auto (C, M, G): ")
dias = int(input("Introduce la cantidad de dias: "))
km = float(input("Introduce los kilometros recorridos: "))

monto = 0

# .upper() convierte la letra a mayúscula para que acepte tanto 'c' como 'C'
if tipo.upper() == 'C':
    monto = 15 * dias + 20 * km
    print(f"Monto a pagar: {monto}")
elif tipo.upper() == 'M':
    monto = 20 * dias + 30 * km
    print(f"Monto a pagar: {monto}")
elif tipo.upper() == 'G':
    monto = 30 * dias + 40 * km
    print(f"Monto a pagar: {monto}")
else:
    print("Error: Tipo de auto no valido.")
