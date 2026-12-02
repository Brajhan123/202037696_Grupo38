# Diccionario que almacena la configuracion de los sensores BME680
mapa_bme680 = {
    # Sensor activo con direccion hexadecimal 0x60
    "0x60": {
        "status": True,
        "calib_val": 12,
        "limit": 100
    },

    # Sensor activo con direccion hexadecimal 0x61
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200
    },

    # Sensor inactivo con direccion hexadecimal 0x62
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

# Muestra en pantalla toda la informacion almacenada
print(mapa_bme680)