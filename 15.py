presupuesto_total = float(input("Ingrese su presupuesto mensual total: "))

gasto_alquiler = float(input("Ingrese el gasto de alquiler/hipoteca: "))
gasto_comida = float(input("Ingrese el gasto en comida: "))
gasto_transporte = float(input("Ingrese el gasto en transporte: "))
gasto_entretenimiento = float(input("Ingrese el gasto en entretenimiento: "))

gastos_totales = gasto_alquiler + gasto_comida + gasto_transporte + gasto_entretenimiento

saldo_restante = presupuesto_total - gastos_totales

print(f"Su saldo restante es: {saldo_restante}")