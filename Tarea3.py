#Python
# ESCENARIO 5: Copie exactamente este bloque para auditar
mppt_phocos = {
    "0x10": {
        "nombre": "Voltaje del Arreglo FV",
        "hardware_source": "PV_ARRAY", 
        "max_safe_value": 150.0,
        "system_flag": True,
     }, 
    "0x11": {
        "nombre": "Corriente de Carga de Batería",
        "hardware_source": "BATTERY", 
        "max_safe_value": 60.0,
        "system_flag": True
    }, 
    "0x15": {
        "nombre": "Estado del Relevador de Salida",
        "hardware_source": "LOAD_RELAY", 
        "max_safe_value": 20.0,
        "system_flag": False
    }, 
}


# Control numérico para limitar las consultas
MAX_BUSQUEDAS = 5
contador = 0

while contador < MAX_BUSQUEDAS:

    consulta = input(
        "\nIngrese una dirección hexadecimal o nombre de registro: "
    ).strip()

    encontrado = False

    # Búsqueda por dirección hexadecimal
    registro = mppt_phocos.get(consulta)

    if registro:
        print("\n=== INFORMACIÓN DEL REGISTRO ===")
        print("Dirección:", consulta)
        print("Nombre:", registro.get("nombre"))
        print("Origen:", registro.get("hardware_source"))
        print("Valor máximo seguro:", registro.get("max_safe_value"))
        print("Bandera del sistema:", registro.get("system_flag"))
        encontrado = True

    else:
        # Búsqueda por nombre de registro
        for direccion, datos in mppt_phocos.items():

            if datos.get("nombre", "").lower() == consulta.lower():

                print("\n=== INFORMACIÓN DEL REGISTRO ===")
                print("Dirección:", direccion)
                print("Nombre:", datos.get("nombre"))
                print("Origen:", datos.get("hardware_source"))
                print("Valor máximo seguro:", datos.get("max_safe_value"))
                print("Bandera del sistema:", datos.get("system_flag"))

                encontrado = True
                break

    if not encontrado:
        print("Registro no encontrado.")

    contador += 1
    print(f"Búsquedas restantes: {MAX_BUSQUEDAS - contador}")

print("\nLímite de búsquedas alcanzado. Programa finalizado.")