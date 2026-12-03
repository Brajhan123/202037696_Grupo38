"""Modelo didactico de consultas del escenario TUF-2000M.

Las direcciones son las del ejercicio UNAD, no un mapa Modbus real.
El manual del fabricante ubica la velocidad en registros distintos.
"""

modbus_tuf = {
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding",
    },
    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input",
    },
    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding",
    },
}

nombres = {
    "caudal instantaneo": "0x01",
    "velocidad del fluido": "0x03",
    "totalizador positivo": "0x09",
}


def consultar(entrada):
    """Devuelve una pareja (direccion, datos) sin lanzar KeyError."""
    clave = entrada.strip().lower()
    if clave.startswith("0x"):
        try:
            clave = f"0x{int(clave, 16):02X}"
        except ValueError:
            return None, None
    else:
        clave = nombres.get(clave)
    return clave, modbus_tuf.get(clave) if clave is not None else None


def main():
    """Consulta interactiva con un maximo didactico de 5 entradas."""
    max_consultas = 5
    print("TUF-2000M | Consulta didactica del Escenario 3")
    for numero in range(1, max_consultas + 1):
        entrada = input(
            f"Consulta {numero}/{max_consultas} "
            "(direccion, nombre o 'salir'): "
        ).strip()
        if entrada.casefold() == "salir":
            print("Consulta finalizada por el usuario.")
            break
        direccion, datos = consultar(entrada)
        if datos is None:
            print("Registro no encontrado. Pruebe 0x01, 0x03 o 0x09.")
            continue
        print(f"Registro: {direccion}")
        for campo in ("unit", "multiplier", "modbus_type"):
            print(f"  {campo}: {datos.get(campo, 'No definido')}")
    else:
        print("Limite de cinco consultas alcanzado.")


if __name__ == "__main__":
    main()
