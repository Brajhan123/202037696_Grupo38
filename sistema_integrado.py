"""Sistema integrado de control industrial y consulta segura de hardware.

Consolida los módulos de control (Tarea 2) y los diccionarios de registros
de sensores/instrumentos (Tarea 3) del Grupo 38 (curso 202037696),
normalizados bajo el estándar de estilo PEP 8.
"""

import time

MAX_CICLOS_BATERIA = 15
MAX_CICLOS_CAUDAL = 50
MAX_LECTURAS_GAS = 10
MAX_MUESTRAS_BOMBA = 20
MAX_CONSULTAS = 5

MAPA_HARDWARE = {
    "mpu6050": {
        "nombre": "Giroscopio e inclinómetro MPU6050 (Escenario 2)",
        "registros": {
            "0x3B": {
                "nombre_registro": "ACCEL_XOUT_H",
                "mascara_bits": "0xFF",
                "frecuencia_hz": 1000,
            },
            "0x3D": {
                "nombre_registro": "ACCEL_YOUT_H",
                "mascara_bits": "0xFF",
                "frecuencia_hz": 1000,
            },
            "0x6B": {
                "nombre_registro": "PWR_MGMT_1",
                "mascara_bits": "0x40",
                "frecuencia_hz": 1000,
            },
        },
        "alias": {
            "accel_xout_h": "0x3B",
            "accel_yout_h": "0x3D",
            "pwr_mgmt_1": "0x6B",
        },
    },
    "tuf2000m": {
        "nombre": "Caudalímetro ultrasónico TUF-2000M (Escenario 3)",
        "registros": {
            "0x01": {
                "unidad": "m3/h",
                "multiplicador": 0.1,
                "tipo_modbus": "Holding",
            },
            "0x03": {
                "unidad": "m/s",
                "multiplicador": 0.01,
                "tipo_modbus": "Input",
            },
            "0x09": {
                "unidad": "m3",
                "multiplicador": 1.0,
                "tipo_modbus": "Holding",
            },
        },
        "alias": {
            "caudal instantaneo": "0x01",
            "velocidad del fluido": "0x03",
            "totalizador positivo": "0x09",
        },
    },
    "sdm630": {
        "nombre": "Analizador de red eléctrica SDM630 (Escenario 4)",
        "registros": {
            "0x00": {
                "fase": "L1",
                "formato_datos": "Float32",
                "limite_alarma": 250,
            },
            "0x06": {
                "fase": "L1",
                "formato_datos": "Float32",
                "limite_alarma": 100,
            },
            "0x46": {
                "fase": "System",
                "formato_datos": "Float32",
                "limite_alarma": 52.0,
            },
        },
        "alias": {
            "tension l1": "0x00",
            "corriente l1": "0x06",
            "frecuencia sistema": "0x46",
        },
    },
    "bme680": {
        "nombre": "Sensor ambiental BME680",
        "registros": {
            "0x60": {
                "estado": True,
                "calibracion": 12,
                "limite": 100,
            },
            "0x61": {
                "estado": True,
                "calibracion": 55,
                "limite": 200,
            },
            "0x62": {
                "estado": False,
                "calibracion": 88,
                "limite": 90,
            },
        },
        "alias": {
            "configuracion de filtro": "0x60",
            "control de gas": "0x61",
            "datos de humedad": "0x62",
        },
    },
}


def controlar_presion_gas(
    presion_inicial=1.5,
    max_lecturas=MAX_LECTURAS_GAS,
):
    """Simula la dosificación de presión en red de gas (XMLP010BC71F)."""
    print("\n--- CONTROL DE PRESIÓN EN RED DE GAS (XMLP010BC71F) ---")
    presion = presion_inicial

    for lectura in range(1, max_lecturas + 1):
        if presion >= 6.0:
            print("CRÍTICO: Ruptura inminente. Abortar operación.")
            break
        if presion < 2.0:
            print("Acción: Inyectando presión a la red.")
            presion += 0.5
        elif presion <= 4.5:
            print("Acción: Flujo nominal estabilizado.")
            presion += 0.1
        else:
            print("Acción: Purga de emergencia abierta.")
            presion -= 0.8

        print(f"Lectura {lectura:02d}: {presion:.1f} Bar")


def evaluar_nivel_bomba(nivel):
    """Determina la acción de bombeo y el nuevo nivel del tanque."""
    if nivel == 0 or nivel == 100:
        return "ERROR: Falla de lectura del sensor.", nivel, False
    if nivel < 15:
        return "Control: Bomba encendida - Nivel bajo.", nivel + 5, True
    if 15 <= nivel <= 85:
        return "Control: Operación hidráulica normal.", nivel + 2, True
    return "Control: Bomba apagada - Tanque lleno.", nivel - 4, True


def controlar_bomba_hidroelectrica(
    nivel_inicial=10,
    max_muestras=MAX_MUESTRAS_BOMBA,
):
    """Ejecuta la simulación acotada de nivel para bomba hidroeléctrica."""
    print("\n--- CONTROL DE NIVEL EN BOMBA HIDROELÉCTRICA ---")
    nivel = nivel_inicial
    monitoreo = True
    muestras = 0

    while monitoreo and muestras < max_muestras:
        muestras += 1
        print(f"Muestra {muestras:02d} | Nivel: {nivel}%")
        accion, nivel, monitoreo = evaluar_nivel_bomba(nivel)
        print(accion)

    if muestras >= max_muestras and monitoreo:
        print(
            "Fin de simulación: límite de muestras alcanzado "
            "sin falla del sensor."
        )


def monitorear_baterias(
    voltaje_inicial=20.0,
    max_ciclos=MAX_CICLOS_BATERIA,
    pausa_seg=0.1,
):
    """Simula el monitoreo y protección de tensión con sensor INA219."""
    print("\n--- MONITOREO CONTINUO DE BATERÍAS (INA219) ---")
    voltios = voltaje_inicial
    carga_conectada = True
    estado_carga = "CONECTADA" if carga_conectada else "DESCONECTADA"
    print(f"Estado inicial: {voltios:.2f} V | Carga: {estado_carga}\n")

    for ciclo in range(1, max_ciclos + 1):
        print(f"Ciclo {ciclo:02d} | Tensión actual: {voltios:.2f} V")

        if voltios > 30.0:
            print(
                "ALERTA CRÍTICA: Sobretensión > 30 V. "
                "Fusible físico abierto."
            )
            print("Apagado de seguridad del controlador...")
            break

        if voltios < 21.0:
            if carga_conectada:
                print(
                    "Protección: Tensión baja (< 21 V). "
                    "Desconectando carga para evitar sulfatación."
                )
                carga_conectada = False
            else:
                print(
                    "Protección: Carga desconectada. "
                    "Esperando recuperación de fuente..."
                )
            voltios += 1.0
        elif 21.0 <= voltios <= 27.5:
            if not carga_conectada:
                print(
                    "Sistema recuperado: Rango de flotación seguro. "
                    "Reconectando carga."
                )
                carga_conectada = True
            print("Estado: Sistema operativo en flotación normal.")
            voltios += 0.2
        else:
            print(
                "Protección: Tensión alta (27.6 V - 30.0 V). "
                "Activando disipador térmico."
            )
            voltios -= 1.5

        time.sleep(pausa_seg)


def controlar_flujo_bioetanol(
    caudal_inicial=None,
    max_ciclos=MAX_CICLOS_CAUDAL,
):
    """Simula el control de flujo en una destiladora de bioetanol."""
    print("\n--- CONTROL DE FLUJO EN DESTILADORA DE BIOETANOL ---")

    if caudal_inicial is None:
        entrada = input("Ingrese el caudal inicial en L/min: ").strip()
        try:
            caudal = float(entrada)
        except ValueError:
            print("Error controlado: el caudal debe ser un número válido.")
            return
    else:
        caudal = float(caudal_inicial)

    for ciclo in range(1, max_ciclos + 1):
        print(f"\nCiclo de control: {ciclo:02d}")

        if caudal > 25:
            print("VALIDACIÓN: Lote descartado por turbulencia.")
            break

        if caudal < 12:
            print("Ajuste: Abriendo electroválvula de entrada.")
            caudal += 1.5
        elif 12 <= caudal <= 18:
            print("Ajuste: Caudal de destilación en zona óptima.")
            caudal += 0.1
        else:
            print("Ajuste: Cerrando compuerta por exceso de flujo.")
            caudal -= 2.0

        print(f"Caudal actualizado: {caudal:.2f} L/min")


def normalizar_clave_hex(entrada):
    """Convierte una entrada hexadecimal a formato estándar '0xNN'."""
    texto = entrada.strip().lower()
    if not texto.startswith("0x"):
        return None
    try:
        valor = int(texto, 16)
        return f"0x{valor:02X}"
    except ValueError:
        return None


def buscar_registro_seguro(equipo_id, entrada):
    """Busca un registro por dirección hex o alias sin lanzar KeyError."""
    equipo = MAPA_HARDWARE.get(equipo_id)
    if equipo is None:
        return None, None

    registros = equipo.get("registros", {})
    alias = equipo.get("alias", {})
    texto = entrada.strip().lower()

    if texto.startswith("0x"):
        direccion = normalizar_clave_hex(texto)
    else:
        direccion = alias.get(texto)

    if direccion is None:
        return None, None

    for clave, datos in registros.items():
        if clave.lower() == direccion.lower():
            return clave, datos

    return None, None


def consultar_equipo(equipo_id, max_consultas=MAX_CONSULTAS):
    """Ejecuta el ciclo de consulta segura para un equipo del diccionario."""
    equipo = MAPA_HARDWARE.get(equipo_id)
    if equipo is None:
        print("Equipo no registrado en el mapa de hardware.")
        return

    print(f"\n--- CONSULTA SEGURA: {equipo['nombre']} ---")
    claves_validas = ", ".join(equipo["registros"].keys())
    print(f"Direcciones disponibles: {claves_validas}")

    for intento in range(1, max_consultas + 1):
        entrada = input(
            f"Consulta {intento}/{max_consultas} "
            "(dirección, nombre o 'salir'): "
        ).strip()

        if entrada.casefold() == "salir":
            print("Consulta finalizada por el usuario.")
            return

        direccion, datos = buscar_registro_seguro(equipo_id, entrada)
        if datos is not None:
            print(f"\n[ÉXITO] Registro encontrado: {direccion}")
            for campo, valor in datos.items():
                etiqueta = campo.replace("_", " ").capitalize()
                print(f"  - {etiqueta}: {valor}")
            return

        restantes = max_consultas - intento
        print(
            f"[CONTROL] El registro '{entrada}' no existe. "
            f"Intentos restantes: {restantes}."
        )

    print("[BLOQUEO] Se alcanzó el límite máximo de consultas.")


def mostrar_menu():
    """Despliega el menú principal del sistema integrado del Grupo 38."""
    print("  SISTEMA INTEGRADO DE CONTROL - GRUPO 38")
    print("1. Control de presión en red de gas (XMLP010BC71F)")
    print("2. Control de nivel en bomba hidroeléctrica")
    print("3. Monitoreo de baterías (INA219)")
    print("4. Control de flujo en destiladora de bioetanol")
    print("5. Consultar registros MPU6050 (Giroscopio)")
    print("6. Consultar registros TUF-2000M (Caudalímetro)")
    print("7. Consultar registros SDM630 (Analizador de red)")
    print("8. Consultar registros BME680 (Sensor ambiental)")
    print("0. Salir")


def main():
    """Punto de entrada principal del sistema de software unificado."""
    acciones = {
        "1": controlar_presion_gas,
        "2": controlar_bomba_hidroelectrica,
        "3": monitorear_baterias,
        "4": controlar_flujo_bioetanol,
        "5": lambda: consultar_equipo("mpu6050"),
        "6": lambda: consultar_equipo("tuf2000m"),
        "7": lambda: consultar_equipo("sdm630"),
        "8": lambda: consultar_equipo("bme680"),
    }

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "0":
            print("Cerrando sistema integrado. Hasta pronto.")
            break

        accion = acciones.get(opcion)
        if accion is not None:
            accion()
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()
