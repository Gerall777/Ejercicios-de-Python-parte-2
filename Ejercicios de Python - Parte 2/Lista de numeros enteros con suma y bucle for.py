# Lista y suma con numeros enteros.

# Necesito sumarlos pero sin usar la funcion sum().
# Debo utilizar el bucle for para recorrer la lista.
# Almacenar y acumular el resultado de una variable.


suma = int(input("Ingresa un numero de suma: "))

lista = [1, 2, 3, 4, 5, 6, 7]

for n in lista:
    suma = suma + n

print(suma)
