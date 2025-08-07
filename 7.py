asientos = {1: True, 2: True, 3: False, 4: True, 5: False}

print("Estado inicial de los asientos:", asientos)

asiento_encontrado = None

for numero_asiento, disponible in asientos.items():
    if disponible:
        asiento_encontrado = numero_asiento
        break

if asiento_encontrado is not None:
    asientos[asiento_encontrado] = False

    print(f"\n¡Reserva exitosa! Se le ha asignado el asiento número {asiento_encontrado}.")

    print("Estado actualizado de disponibilidad de asientos: ", asientos)
else:
    print("\nLo sentimos, no hay asientos disponibles en este momento.")