# Programa de consulta segura del sensor BME680

mapa_bme680 = {
    "0x60": {
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

# Relacion entre los nombres y las direcciones
nombres_registros = {
    "configuracion de filtro": "0x60",
    "control de gas": "0x61",
    "datos de humedad": "0x62"
}

max_intentos = 3
intentos = 0

while intentos < max_intentos:
    consulta = input(
        "Ingrese una direccion hexadecimal o nombre del registro: "
    ).strip().lower()

    # Si se ingreso un nombre, se obtiene su direccion
    if not consulta.startswith("0x"):
        direccion = nombres_registros.get(consulta)
    else:
        direccion = consulta

    # Busqueda segura del registro
    registro = mapa_bme680.get(direccion)

    if registro:
        print("\nRegistro encontrado correctamente")
        print("Direccion:", direccion)
        print("Estado:", registro.get("status"))
        print("Calibracion:", registro.get("calib_val"))
        print("Limite:", registro.get("limit"))
        break
    else:
        intentos += 1
        restantes = max_intentos - intentos
        print("Registro no encontrado.")
        print("Intentos restantes:", restantes)

if intentos == max_intentos:
    print("\nConsulta finalizada por limite de intentos.")