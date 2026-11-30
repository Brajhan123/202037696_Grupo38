#SCRIPT DE CONSULTA SEGURA - ESCENARIO 4 (SDM630)

power_sdm = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52.0
    }
}

def consultar_registros_hardware():
    print(" SISTEMA DE CONSULTA SEGURA - ANALIZADOR SDM630 ")
  
    
    # Control numérico para evitar desbordamientos / bucles infinitos
    intentos_actuales = 0
    max_intentos = 3
    
    while intentos_actuales < max_intentos:
        # Solicitar dirección hexadecimal al usuario
        registro = input("\nIngrese la dirección hexadecimal (ej. 0x00, 0x06, 0x46): ").strip()
        
        # Uso del método seguro .get() para evitar excepciones
        especificaciones = power_sdm.get(registro)
        
        if especificaciones:
            print(f"\n[ÉXITO] Consulta exitosa para el registro: {registro}")
            print(f"  • Fase asignada: {especificaciones.get('phase')}")
            print(f"  • Formato de datos: {especificaciones.get('data_format')}")
            print(f"  • Límite de alarma: {especificaciones.get('alarm_threshold')}")
            break
        else:
            intentos_actuales += 1
            intentos_restantes = max_intentos - intentos_actuales
            print(f"\n[CONTROL] El registro '{registro}' no existe en el mapa de memoria.")
            print(f"Intentos fallidos: {intentos_actuales}. Te quedan {intentos_restantes} intento(s).")
            
            if intentos_restantes > 0:
                print("Por favor, intente con una dirección válida (0x00, 0x06, 0x46).")
            
    if intentos_actuales == max_intentos:
        print("\n[BLOQUEO DE SEGURIDAD] Se alcanzó el límite máximo de intentos.")
        print("Ciclo finalizado por control numérico para prevenir desbordamiento.")

# Ejecución de la función de consulta
if __name__ == "__main__":
    consultar_registros_hardware()
