# ESCENARIO 4: Control de flujo en destiladora de bioetanol

# Solicita el caudal inicial medido por el sistema
caudal = float(input("Ingrese el caudal inicial en L/min: "))

# Realiza un máximo de 50 ciclos de control
for ciclo in range(50):
    print(f"\nCiclo de control: {ciclo + 1}")

    # Descarta el lote si el caudal supera el límite de seguridad
    if caudal > 25:
        print("VALIDACIÓN: Lote descartado por turbulencia")
        break

    # Aumenta el caudal cuando se encuentra por debajo del mínimo
    if caudal < 12:
        print("Ajuste: Abriendo electroválvula de entrada")
        caudal += 1.5

    # Mantiene un ajuste pequeño dentro del rango adecuado
    elif 12 <= caudal <= 18:
        print("Ajuste: Caudal de destilación en zona óptima")
        caudal += 0.1

    # Reduce el caudal cuando está por encima del rango adecuado
    else:
        print("Ajuste: Cerrando compuerta por exceso de flujo")
        caudal -= 2.0

    # Muestra el resultado después de cada ajuste
    print(f"Caudal actualizado: {caudal:.2f} L/min")