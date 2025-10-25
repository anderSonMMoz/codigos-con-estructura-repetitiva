#Escribe un programa que pida al usuario un número y luego calcule su factorial utilizando un bucle while. El factorial de un número n es el producto de todos los números enteros desde 1 hasta n.
Numero = int(input("Ingrese un numero entero positivo para calcular su factorial: "))
factorial = 1
contador = 1
while contador <= Numero:
    factorial *= contador
    contador += 1
print("El factorial de", Numero, "es:", factorial)