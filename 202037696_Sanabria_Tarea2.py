"""Simulador didactico de control de nivel para bomba hidroeléctrica.

Umbrales tomados del Escenario 3 de la Tarea 2 de la UNAD.
No implementa control industrial real ni comunicacion con el sensor.
"""

MAX_MUESTRAS = 20


def evaluar_nivel(nivel):
    """Determina la accion y el siguiente nivel simulado.

    Los valores 0 y 100 representan falla de sensor segun el ejercicio.
    """
    if nivel == 0 or nivel == 100:
        return "ERROR: Falla de lectura del sensor", nivel, False
    if nivel < 15:
        return "Control: Bomba encendida - Nivel bajo", nivel + 5, True
    if 15 <= nivel <= 85:
        return "Control: Operacion hidraulica normal", nivel + 2, True
    return "Control: Bomba apagada - Tanque lleno", nivel - 4, True


def simular_bombeo(nivel=10, max_muestras=MAX_MUESTRAS):
    """Entrega los mensajes producidos por una simulacion acotada."""
    mensajes = []
    monitoreo = True
    muestras = 0

    while monitoreo and muestras < max_muestras:
        muestras += 1
        mensajes.append(f"Muestra {muestras:02d} | Nivel: {nivel}%")
        accion, nivel, monitoreo = evaluar_nivel(nivel)
        mensajes.append(accion)

    if muestras >= max_muestras and monitoreo:
        mensajes.append(
            "FIN DE SIMULACION: limite de muestras alcanzado "
            "sin falla del sensor."
        )
    return mensajes


if __name__ == "__main__":
    for mensaje in simular_bombeo():
        print(mensaje)
