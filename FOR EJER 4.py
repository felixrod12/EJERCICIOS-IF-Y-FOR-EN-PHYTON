ancho = int(input("Introduce el ancho del rectangulo: "))
alto = int(input("Introduce el alto del rectangulo: "))
print()

for i in range(alto):
    for j in range(ancho):
        print("*", end="") # end="" evita que haga un salto de línea automático
    print() # Hace el salto de línea al terminar la fila
