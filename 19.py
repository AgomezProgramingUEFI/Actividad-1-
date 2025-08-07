lista_a = [1, 2, 3, 4, 5, 6]
lista_b = [4, 5, 6, 7, 8, 9]

comunes = [elemento for elemento in lista_a if elemento in lista_b]

print(f"Lista A: {lista_a}")
print(f"Lista B: {lista_b}")
print(f"Elementos comunes: {comunes}")