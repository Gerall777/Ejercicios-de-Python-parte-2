# Intersecion de Listas.

lista1 = (1, 2, 3, 4, 5, 6, 7)
lista2 = (1, 3, 4, 6, 8, 10)

iguales = []

for n in lista1:

    if n in lista2:
        iguales.append(n)

print(iguales)
