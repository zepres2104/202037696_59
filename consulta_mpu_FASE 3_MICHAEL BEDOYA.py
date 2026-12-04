

registro_mpu = {
    "0X3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },
    "0X3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xE0,
        "sampling_rate": 1000
    },
    "0X6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100
    }
}

max_consultas = 3

for intento in range(max_consultas):
    direccion = input(
        "Escribe una dirección (0x3B, 0x3D o 0x6B): "
    ).strip().upper()

    datos = registro_mpu.get(direccion)

    if datos is not None:
        print("Registro encontrado:", datos)
    else:
        print("Registro no encontrado.")

    print("Consulta", intento + 1, "de", max_consultas)
