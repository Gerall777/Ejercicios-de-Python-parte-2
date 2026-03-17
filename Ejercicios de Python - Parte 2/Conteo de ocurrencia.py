# Conteo de ocurrencia (Ejercicio5).

numeros = [1, 2, 3, 1, 3, 4, 2, 5, 6, 3, 7, 8, 6, 7, 9]

busqueda = int(input("Escribe el numero que quieres buscar dentro de la lista: "))

contador = 0

for n in numeros:
    if n == busqueda:
        contador += 1

print(f"El numero {busqueda} aparece {contador} veces dentro de la lista. ")
