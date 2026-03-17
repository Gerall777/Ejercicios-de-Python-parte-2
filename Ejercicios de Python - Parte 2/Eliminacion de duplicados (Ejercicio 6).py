# Eliminacion de duplicados (Ejercicio 6)

numeros = [10, 20, 10, 20, 40, 30, 60, 50, 60]

sin_duplicar = []

for n in numeros:
    if n not in sin_duplicar:
        sin_duplicar.append(n)

print(f"Numeros de la lista: {numeros}")
print(f"Lista sin duplicados: {sorted(sin_duplicar)}")
