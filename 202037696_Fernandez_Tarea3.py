# TAREA 3 - Escenario 2: Giroscopio e inclinómetro MPU6050
# Diccionario de registros y programa de consulta segura

registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 1000
    }
}

max_consultas = 5

for consulta in range(max_consultas):
    dato = input(
        "Ingrese una dirección (0x3B, 0x3D, 0x6B) "
        "o el nombre del registro. Escriba SALIR para terminar: "
    ).strip().upper()

    if dato == "SALIR":
        print("Consulta finalizada.")
        break

    direccion = dato

    if dato not in registro_mpu:
        direccion = None

        for clave, valores in registro_mpu.items():
            if valores.get("register_name", "").upper() == dato:
                direccion = clave
                break

    datos = registro_mpu.get(direccion) if direccion else None

    if datos is not None:
        print("\nRegistro encontrado")
        print("Dirección:", direccion)
        print("Nombre:", datos.get("register_name", "No disponible"))
        print("Máscara:", hex(datos.get("bit_mask", 0)))
        print(
            "Frecuencia de referencia:",
            datos.get("sampling_rate", "No disponible")
        )
    else:
        print("Error controlado: registro no encontrado.")
else:
    print("Se alcanzó el máximo de consultas.")
