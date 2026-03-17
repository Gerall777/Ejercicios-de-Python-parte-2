#inversion de lista.

nombres = ("Gerardo", "Alberto", "Maria", "Jose", "Felipe")

nombres_invertidos = []


for n in range(len(nombres) -1, -1, -1):
	
	nombres_invertidos.append(nombres[n])
	
	
print(nombres)	
print(tuple(nombres_invertidos))