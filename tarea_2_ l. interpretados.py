# Inicialización de variable simulada para pruebas locales
presion = 1.5
print("--- Iniciando Simulación de Red de Gas ---")

# Restricción: Monitoreo limitado a 10 lecturas consecutivas
for lectura in range(10):
    print(f"\nLectura {lectura + 1} - Presión actual: {presion:.1f} Bar")
    
    # 1. Parada crítica de seguridad (Aborta la operación)
    if presion >= 6.0:
        print("CRÍTICO: Ruptura inminente. Abortar.")
        break
        
    # 2. Evaluación de rangos operativos
    if presion < 2.0:
        print("Acción: Inyectando presión a la red")
        presion += 0.5
    elif presion >= 2.0 and presion <= 4.5:
        print("Acción: Flujo nominal estabilizado")
        presion += 0.1
    else:
        print("Acción: Purga de emergencia abierta")
        presion -= 0.8


