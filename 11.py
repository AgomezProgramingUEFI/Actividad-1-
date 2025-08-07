Temperatura = float(input("Ingrese la temperatura de la habitación en grados °C: "))

if Temperatura >= 20 and Temperatura <= 25:
    print("La temperatura de la habitación esta en un rango normal")
elif Temperatura < 20:
    print("La temperatura de la habitación esta en un rango mas bajo de lo normal")
elif Temperatura > 25:
    print("La temperatura de la habitación esta en un rango mas alto de lo normal")

print(f"La temperatura de la habitación es de {Temperatura}°C")