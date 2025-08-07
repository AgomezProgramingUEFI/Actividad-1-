montoCuenta = float(input("Ingrese el valor del monto de la cuenta: "))
propina = float(input("Ingrese el porcentaje de la propina: "))

porcentajePropina = propina / 100
propinaFinal = montoCuenta * porcentajePropina
totalCuenta = montoCuenta + propinaFinal

print(f"Monto de cuenta: {montoCuenta}")
print(f"La propina que corresponde dar es de: {propinaFinal}")
print(f"El total a pagar es: {totalCuenta}")