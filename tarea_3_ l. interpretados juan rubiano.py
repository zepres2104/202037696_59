# Script de Consulta Dinámica para Sensor BME680
mapa_bme680 = {
    "0x60": {"status": True, "calib_val": 12, "limit": 100},
    "0x61": {"status": True, "calib_val": 55, "limit": 200},
    "0x62": {"status": False, "calib_val": 88, "limit": 90}
}

intentos = 0
MAX_INTENTOS = 3  # Control numérico de ciclos para eficiencia de memoria

print("--- Sistema de Consulta de Registros BME680 ---")

while intentos < MAX_INTENTOS:
    direccion = input("\nIngrese la dirección hexadecimal del registro (ej. 0x60): ").strip()

    # Búsqueda segura con el método .get()
    registro = mapa_bme680.get(direccion)

    if registro:
        print(f"Registro encontrado en {direccion}:")
        for parametro, valor in registro.items():
            print(f"  -> {parametro}: {valor}")
        break  # Consulta exitosa, rompe el ciclo
    else:
        intentos += 1
        print(f"Dirección {direccion} no válida. Intentos restantes: {MAX_INTENTOS - intentos}")

if intentos == MAX_INTENTOS:
    print("\nCiclo bloqueado: Se superó el límite de intentos seguros en la terminal.")
