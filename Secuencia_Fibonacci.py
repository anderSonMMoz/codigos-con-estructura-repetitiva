#Escribe un programa que imprima la serie de Fibonacci hasta el enésimo término, donde el valor de n lo ingresa el usuario, utilizando un bucle for.
n = int(input("Ingrese el numero de terminos de la secuencia de Fibonacci que desea ver: "))
a, b = 0, 1
for _ in range(n):
    print(a)
    a, b = b, a + b