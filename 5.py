lista_de_compras = []
while True:
    print("\nMenú de Lista de Compras")
    print("1. Agregar un producto")
    print("2. Eliminar un producto")
    print("3. Mostrar la lista de compras")
    print("4. Salir")
    
    opcion = input("Seleccione una opción (1-4): ")

    if opcion == '1':
        producto = input("Ingrese el nombre del producto a agregar: ")
        lista_de_compras.append(producto)
        print(f"'{producto}' ha sido agregado a la lista.")
        
    elif opcion == '2':
        producto = input("Ingrese el nombre del producto a eliminar: ")
        if producto in lista_de_compras:
            lista_de_compras.remove(producto)
            print(f"'{producto}' ha sido eliminado de la lista.")
        else:
            print(f"Error: '{producto}' no se encuentra en la lista.")
            
    elif opcion == '3':
        if not lista_de_compras:
            print("La lista de compras está vacía.")
        else:
            print("\nTu Lista de Compras")
            for i, producto in enumerate(lista_de_compras, 1):
                print(f"{i}. {producto}")
            
    elif opcion == '4':
        print("Fin de la lista de compras")
        break
        
    else:
        print("Opción no válida. Por favor, intente de nuevo.")