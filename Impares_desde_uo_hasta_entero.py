#Escribe un programa que pida al usuario un número entero positivo y luego imprima todos los números impares desde 1 hasta el número ingresado utilizando un bucle while.
Numero = int(input("Ingrese un numero entero positivo: "))
contador = 1
while contador <= Numero:
    if contador % 2 != 0:
        print(contador)
    contador += 1