numeros = [10, 20, 30, 40, 50]

suma = 0
cantidad = 0

for numero in numeros:
    suma += numero
    cantidad += 1

if cantidad > 0:
    promedio = suma / cantidad
    print("El promedio es:", promedio)
else:
    print("La lista está vacía, no se puede calcular el promedio.")
