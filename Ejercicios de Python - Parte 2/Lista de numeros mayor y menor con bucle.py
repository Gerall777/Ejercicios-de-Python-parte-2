# Busqueda de Maximo y Minimo.

"""**📊 Ejercicio 3: Búsqueda de Máximo y Mínimo**
**📌 Enunciado:** Encuentre el número mayor y el número menor dentro de una lista de números, sin utilizar las funciones max() ni min().
**⚙️ Requerimientos:**
Recorrer la lista con un bucle.
Utilizar estructuras condicionales para comparar cada número con las variables de máximo y mínimo actual.
"""


numeros = [11, 17]

mayor = numeros[0]
menor = numeros[0]


for n in numeros:

    if n > mayor:
        mayor = n

    if n < menor:
        menor = n

print(f"El numero mayor es: {mayor}")
print(f"El numero menor es: {menor}")
