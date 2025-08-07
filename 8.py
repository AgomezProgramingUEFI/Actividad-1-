montoPrestamo = float(input("Ingrese el monto del prestamo: "))
tasaInteresAnual = float(input("ingrese la tasa de interes anual: "))
numMeses = int(input("Ingrese el número de meses: "))

interesAnual = tasaInteresAnual / 100
interesMensual = interesAnual / 12

procces1 = interesMensual * (1 + interesMensual) ** numMeses
procces2 = (1 + interesMensual) ** numMeses - 1
pagoMensual = montoPrestamo * (procces1 / procces2) 

print(f"El pago mensual del prestamo es de ${pagoMensual}")