producto = input("Ingrese un producto: ")
precioProducto = float(input("Ingrese el precio del producto: "))
descProducto = float(input("Ingrese el descuento a aplicar del producto: "))

desc = descProducto / 100
descFinal = precioProducto * desc
precioFinal =precioProducto - descFinal

print(f"Nombre del producto: {producto}")
print(f"Precio del producto: ${precioProducto}")
print(f"El descuento aplicado al producto es de ${descFinal}")
print(f"El precio del producto es de ${precioFinal}")