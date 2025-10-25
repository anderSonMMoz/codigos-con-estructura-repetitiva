Tabla = int(input("Ingrese un numero para ver su tabla de multiplicar: "))
contador = 1
for contador in range(1, 11):
    resultado = Tabla * contador
    print(Tabla, "x", contador, "=", resultado)