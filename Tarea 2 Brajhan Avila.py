import time

# --- INICIALIZACIÓN DE ESTADO INICIAL ---
# En sistemas embebidos reales, se parte de un estado conocido y seguro
voltios = 20.0  # Primera lectura simulada del sensor INA219 (V)
carga_conectada = True  # Variable de estado físico de la carga

print("=== INICIANDO SISTEMA DE MONITOREO CONTINUO DE BATERÍAS ===")
print(f"Estado inicial del sistema: {voltios:.2f}V | Carga: {'CONECTADA' if carga_conectada else 'DESCONECTADA'}\n")

# Bucle infinito (Simulación de un microcontrolador que nunca deja de monitorear)
while True:
    print(f"Lectura actual de tensión: {voltios:.2f}V")
    
    # 1. FALLA CRÍTICA IRREVERSIBLE: Sobretensión extrema
    if voltios > 30.0:
        print("¡ALERTA CRÍTICA!: Sobretensión > 30V. Fusible físico abierto (Tripped).")
        print("Apagado de seguridad del controlador...")
        break  # Interrupción física de la ejecución por daño del fusible
        
    # 2. PROTECCIÓN POR BAJA TENSIÓN (Descarga profunda)
    elif voltios < 21.0:
        if carga_conectada:
            print("Protección: Tensión críticamente baja (<21V). Desconectando carga para evitar sulfatación.")
            carga_conectada = False
        else:
            print("Protección: Carga desconectada. Esperando recuperación de carga/panel...")
        
        # Simulación de recuperación gradual por carga solar o fuente externa
        voltios += 1.0

    # 3. ZONA DE FLOTACIÓN SEGURA
    elif 21.0 <= voltios <= 27.5:
        if not carga_conectada:
            print("Sistema recuperado: Tensión en rango de flotación segura. Reconectando carga.")
            carga_conectada = True
        print("Estado: Sistema operativo en flotación normal.")
        
        # Simulación de variación operativa normal
        voltios += 0.2

    # 4. DISIPACIÓN TÉRMICA / SOBRECARGA MODERADA
    else:  # Voltaje entre 27.6V y 30.0V
        print("Protección: Tensión alta (27.6V - 30V). Activando disipador térmico/resistencia de freno.")
        voltios -= 1.5  # Reducción de tensión por disipación activa
        
    time.sleep(0.5)  # Período de muestreo (frecuencia de monitoreo)
