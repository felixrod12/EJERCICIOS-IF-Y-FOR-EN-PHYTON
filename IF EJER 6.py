velocidad = int(input("Introduce la velocidad (km/h): "))

if velocidad < 60:
    print("Resultado: OK")
elif velocidad >= 60 and velocidad <= 65:
    print("Resultado: advertencia")
elif velocidad >= 66 and velocidad <= 75:
    print("Resultado: multa media")
else:
    print("Resultado: multa alta")
