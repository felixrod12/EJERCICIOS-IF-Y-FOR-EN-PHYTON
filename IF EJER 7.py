a = float(input("Introduce el primer numero (a): "))
op = input("Introduce el operador (+, -, *, /): ")
b = float(input("Introduce el segundo numero (b): "))

if op == '+':
    print(f"Resultado: {a + b}")
elif op == '-':
    print(f"Resultado: {a - b}")
elif op == '*':
    print(f"Resultado: {a * b}")
elif op == '/' and b != 0:
    print(f"Resultado: {a / b}")
else:
    print("Error")
