from models.reserva import Reserva

def elegir_asiento(vuelo):
    print("\nASIENTOS: [X] ocupado  [número] disponible\n")
    
    for i in range(1, 71):
        if i in vuelo.asientos_ocupados:
            print(f"[ X]", end=" ")
        else:
            print(f"[{i:2}]", end=" ")
        if i % 10 == 0:
            print()

    while True:
        try:
            asiento = int(input("\nElija su asiento: "))
            if asiento < 1 or asiento > 70:
                print("Número inválido, debe ser entre 1 y 70")
            elif asiento in vuelo.asientos_ocupados:
                print("Ese asiento está ocupado, elija otro")
            else:
                vuelo.asientos_ocupados.append(asiento)
                return asiento
        except ValueError:
            print("Ingrese un número válido")

def obtener_destinos(vuelos):
    destinos = []
    for vuelo in vuelos:
        if vuelo.destino not in destinos:
            destinos.append(vuelo.destino)
    return destinos

def hacer_reservas(usuarios, vuelos):
    reservas = []
    destinos = obtener_destinos(vuelos)

    for usuario in usuarios:
        print(f"\nReserva para: {usuario.nombre}")
        print("\nDESTINOS DISPONIBLES:")
        for i, destino in enumerate(destinos):
            print(f"{i+1}. {destino}")

        opcion_destino = int(input("Seleccione destino: "))
        destino_elegido = destinos[opcion_destino - 1]

        vuelos_filtrados = [v for v in vuelos if v.destino == destino_elegido]

        print("\nVUELOS DISPONIBLES:")
        for i, vuelo in enumerate(vuelos_filtrados):
            print(f"{i+1}. {vuelo.codigo} - Hora: {vuelo.hora}")

        opcion_vuelo = int(input("Seleccione vuelo: "))
        vuelo_seleccionado = vuelos_filtrados[opcion_vuelo - 1]

        asiento = elegir_asiento(vuelo_seleccionado)
        reservas.append(Reserva(usuario, vuelo_seleccionado, asiento))

    return reservas