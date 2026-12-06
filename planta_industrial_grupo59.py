import time

# =====================================================================
# DICCIONARIOS DE REGISTROS DE HARDWARE (TAREA 3)
# =====================================================================
REGISTRO_MPU6050 = {
    "0X3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0X3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xE0,
        "sampling_rate": 1000,
    },
    "0X6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100,
    },
}

MAPA_BME680 = {
    "0x60": {"status": True, "calib_val": 12, "limit": 100},
    "0x61": {"status": True, "calib_val": 55, "limit": 200},
    "0x62": {"status": False, "calib_val": 88, "limit": 90},
}


# =====================================================================
# MÓDULOS DE CONTROL DE PROCESOS INDUSTRIALES (TAREA 2)
# =====================================================================
def controlar_autoclave(temp_inicial=110.0, max_ciclos=20):
    """Simula control térmico en autoclave con sensor MAX31855."""
    print("\n--- ESTACIÓN 1: CONTROL DE TEMPERATURA AUTOCLAVE ---")
    sistema_activo = True
    temperatura = temp_inicial
    ciclo = 0

    while sistema_activo and ciclo < max_ciclos:
        ciclo += 1
        print(f"Ciclo {ciclo:02d} | Temperatura: {temperatura:.1f} °C")

        if temperatura > 130:
            print("  [ALERTA CRÍTICA] Parada de emergencia por sobrecalent.")
            sistema_activo = False
        elif temperatura < 115:
            print("  Estado: Calentando autoclave (+2 °C)")
            temperatura += 2
        elif 115 <= temperatura <= 121:
            print("  Estado: Fase estable de esterilización (+1 °C)")
            temperatura += 1
        else:
            print("  Estado: Enfriamiento activo (-3 °C)")
            temperatura -= 3

        time.sleep(0.15)

    print("Fin de ciclo en estación Autoclave.")


def monitorear_baterias(voltaje_inicial=20.0, max_ciclos=15):
    """Supervisa tensión y protección de respaldo energético."""
    print("\n--- ESTACIÓN 2: SISTEMA DE RESPALDO Y BATERÍAS ---")
    chequeo_baterias = True
    voltios = voltaje_inicial
    ciclos = 0

    while chequeo_baterias and ciclos < max_ciclos:
        ciclos += 1
        print(f"Ciclo {ciclos:02d} | Voltaje actual: {voltios:.1f} V")

        if voltios > 30:
            print("  [PELIGRO] Sobretensión extrema. Fusible abierto.")
            chequeo_baterias = False
        elif voltios < 21:
            print("  Protección: Desconexión de carga por descarga (+1.0 V)")
            voltios += 1.0
        elif 21 <= voltios <= 27.5:
            print("  Protección: Sistema operativo en flotación (+0.2 V)")
            voltios += 0.2
        else:
            print("  Protección: Disipador térmico activado (-1.5 V)")
            voltios -= 1.5

        time.sleep(0.15)


def regular_red_gas(presion_inicial=1.5, max_lecturas=10):
    """Controla presión y válvulas de seguridad en línea de gas."""
    print("\n--- ESTACIÓN 3: REGULACIÓN DE RED DE GAS INDUSTRIAL ---")
    presion = presion_inicial

    for lectura in range(max_lecturas):
        print(f"Lectura {lectura + 1:02d} | Presión actual: {presion:.1f} Bar")

        if presion >= 6.0:
            print("  [CRÍTICO] Ruptura inminente. Operación abortada.")
            break

        if presion < 2.0:
            print("  Acción: Inyectando presión a la red (+0.5 Bar)")
            presion += 0.5
        elif 2.0 <= presion <= 4.5:
            print("  Acción: Flujo nominal estabilizado (+0.1 Bar)")
            presion += 0.1
        else:
            print("  Acción: Purga de emergencia abierta (-0.8 Bar)")
            presion -= 0.8

        time.sleep(0.15)


# =====================================================================
# MÓDULOS DE TELEMETRÍA Y ACTUADORES (TAREAS 3 Y 4)
# =====================================================================
def consultar_registros_mpu():
    """Consulta parámetros de configuración del acelerómetro MPU6050."""
    print("\n--- ESTACIÓN 4: TELEMETRÍA INERCIAL (SENSOR MPU6050) ---")
    max_consultas = 3

    for intento in range(max_consultas):
        direccion = input(
            "Ingrese dirección MPU (0x3B, 0x3D o 0x6B): "
        ).strip().upper()
        datos = REGISTRO_MPU6050.get(direccion)

        if datos is not None:
            print(f"  Registro encontrado: {datos}")
        else:
            print("  Registro no encontrado en mapa de memoria.")

        print(f"  Consulta {intento + 1} de {max_consultas}")


def consultar_registros_bme680():
    """Consulta registros ambientales del sensor BME680."""
    print("\n--- ESTACIÓN 5: TELEMETRÍA AMBIENTAL (SENSOR BME680) ---")
    intentos = 0
    max_intentos = 3

    while intentos < max_intentos:
        direccion = input(
            "Ingrese dirección hexagonal BME680 (ej. 0x60): "
        ).strip().lower()
        registro = MAPA_BME680.get(direccion)

        if registro:
            print(f"  Registro encontrado en {direccion}:")
            for parametro, valor in registro.items():
                print(f"    -> {parametro}: {valor}")
            break

        intentos += 1
        restantes = max_intentos - intentos
        print(f"  Dirección no válida. Intentos restantes: {restantes}")

        if intentos == max_intentos:
            print("  [BLOQUEO] Límite de intentos seguros superado.")


def procesar_coordenadas_servo(lecturas):
    """Convierte ángulos flotantes a enteros validando rango (0°-180°)."""
    print("\n--- ESTACIÓN 6: CONTROL OPTIMIZADO DE SERVOMOTORES ---")
    inicio_cpu = time.perf_counter()
    angulos_enteros = [int(angulo) for angulo in lecturas]
    fin_cpu = time.perf_counter()

    tiempo_us = (fin_cpu - inicio_cpu) * 1_000_000
    print(f"  Tiempo de procesamiento CPU: {tiempo_us:.2f} µs")

    for angulo in angulos_enteros:
        if angulo < 0 or angulo > 180:
            print(f"  [ALERTA] Ángulo {angulo}° fuera de límite (0°-180°).")
        else:
            duty = 2.5 + (angulo / 180.0) * 10.0
            print(f"  Actuador en {angulo:3d}° -> PWM Duty: {duty:.2f}%")


# =====================================================================
# CONSOLA CENTRAL DE SUPERVISIÓN SCADA (CLI)
# =====================================================================
def ejecutar_scada():
    """Despliega el menú principal interactivo de la planta."""
    while True:
        print("\n" + "=" * 64)
        print("  PLANTA INDUSTRIAL AUTOMATIZADA - UNAD (GRUPO 202037696_59)")
        print("=" * 64)
        print("  [1] Control Térmico de Autoclave (MAX31855)")
        print("  [2] Supervisión de Banco de Baterías")
        print("  [3] Regulación de Presión en Red de Gas")
        print("  [4] Consulta de Registros Sensor MPU6050")
        print("  [5] Consulta de Registros Sensor BME680")
        print("  [6] Control Optimizado de Servomotores (Brazo Robot)")
        print("  [7] EJECUTAR CICLO INTEGRAL DE PLANTA (AUTOMÁTICO)")
        print("  [0] Apagar Sistema SCADA")
        print("-" * 64)

        opcion = input("Operador > Seleccione proceso: ").strip()

        if opcion == "1":
            controlar_autoclave()
        elif opcion == "2":
            monitorear_baterias()
        elif opcion == "3":
            regular_red_gas()
        elif opcion == "4":
            consultar_registros_mpu()
        elif opcion == "5":
            consultar_registros_bme680()
        elif opcion == "6":
            muestras = [45.5, 90.2, 195.4, 179.9]
            procesar_coordenadas_servo(muestras)
        elif opcion == "7":
            print("\n>>> INICIANDO SECUENCIA INTEGRAL DE PLANTA <<<")
            monitorear_baterias(20.0, 5)
            regular_red_gas(1.5, 5)
            controlar_autoclave(110.0, 6)
            procesar_coordenadas_servo([45.5, 90.2, 179.9])
            print(">>> SECUENCIA INTEGRAL FINALIZADA <<<")
        elif opcion == "0":
            print("Apagando consola industrial. Hasta luego.")
            break
        else:
            print("[AVISO] Opción inválida. Digite un número del 0 al 7.")


if __name__ == "__main__":
    ejecutar_scada()
