# ESCENARIO 5: Copie exactamente este bloque para auditar
chequeo_baterias = True
voltios = 20.0
ciclos = 0
MAX_CICLOS = 30
while chequeo_baterias and ciclos < MAX_CICLOS:
        print(f"\n--- ciclo {ciclos + 1} voltaje acutal: {voltios} V")
        if voltios > 30:
            print ("PELIGRO: Sobretensión extrema. Fusible abierto.")
            chequeo_baterias = False
        elif voltios < 21:
            print("Protección: Desconexión de carga por descarga")
            voltios += 1.0
        elif voltios >= 21 and voltios <= 27.5:
         print("Protección: Sistema operativo en flotación")
         voltios += 0.2
        ciclos += 1
else:
        print("Protección: Disipador térmico activado")
voltios -= 1.5