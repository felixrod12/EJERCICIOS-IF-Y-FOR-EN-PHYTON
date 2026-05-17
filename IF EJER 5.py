nota = int(input("Introduce una nota (0-20): "))

if nota < 0 or nota > 20:
    print("Error: La nota debe estar entre 0 y 20.")
elif nota >= 18 and nota <= 20:
    print("Letra correspondiente: A")
elif nota >= 14 and nota <= 17:
    print("Letra correspondiente: B")
elif nota >= 12 and nota <= 13:
    print("Letra correspondiente: C")
else:
    print("Letra correspondiente: D")
