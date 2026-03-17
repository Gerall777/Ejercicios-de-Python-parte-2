"""**🔍 Ejercicio 2: Filtrado de Numeros Pares**
**📌 Enunciado:** A partir de una lista de numeros enteros, cree una nueva lista que contenga unicamente los numeros pares de la lista original.
**⚙️ Requerimientos:**
Declarar una lista inicial y una lista vacia para los resultados.
Utilizar un bucle y el operador modulo (%).
Usar el metodo append() para agregar elementos a la nueva lista."""

lista_original = [1, 2, 3, 4, 5, 6, 7, 8, 9]

lista_nueva = []

for n in lista_original:

    if n % 2 == 0:
        lista_nueva.append(n)

        print("Lista original:", lista_original)
        print("Lista nueva:", lista_nueva)
