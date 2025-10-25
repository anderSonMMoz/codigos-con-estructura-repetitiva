#scribe un programa que pida al usuario un número entero positivo. El programa debe contar cuántos dígitos tiene el número utilizando un bucle while.
Numero = int(input("Ingrese un numero positivo: "))
contador = 0
while Numero > 0:
    Numero //= 10
    contador += 1   
print("El numero tiene ", contador, " digitos.")