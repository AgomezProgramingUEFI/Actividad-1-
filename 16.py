distancia_km = float(input("Ingrese la distancia total del viaje en kilómetros: "))

velocidad_promedio_kmh = float(input("Ingrese la velocidad promedio en kilómetros por hora: "))

tiempo_total_horas = distancia_km / velocidad_promedio_kmh

horas = int(tiempo_total_horas)

minutos = (tiempo_total_horas - horas) * 60

print("Resumen del Viaje")
print(f"Distancia Total: {distancia_km} km")
print(f"Velocidad Promedio: {velocidad_promedio_kmh} km/h")
print(f"Tiempo de Viaje Estimado: {tiempo_total_horas:.2f} horas")
print(f"Lo que equivale a: {horas} horas y {minutos:.0f} minutos.")