tabla = {}

while True:
    print("-----TORNEO DE FUTBOL------")
    print("1. Agregar equipo")
    print("2. Registrar resultado")
    print("3. Mostrar tabla de posiciones")
    print("4. Eliminar equipo")
    print("5. Salir del programa")

    opcion = int(input("Elegí una opcion: "))

    if opcion == 1:
        print("-----AGREGANDO EQUIPO-----")
        equipo = input("Ingrese nombre del equipo: ").lower()

        if equipo in tabla:
            print("Ese equipo ya esta agregado")
            print()
        else:
            tabla[equipo] = 0
            print(f"Equipo {equipo} agregado correctamente")
            print()
    elif opcion == 2:
        print("-----REGISTRANDO RESULTADOS-----")

        local = input("Ingrese equipo local: ").lower()
        visitante = input("Ingrese equipo visitante: ").lower()

        if local in tabla and visitante in tabla:
            marcador = input("Ingrese los resultados, formato (4 - 2): ")

            if " - " in marcador:
                partes = marcador.split(" - ")

                if len(partes) == 2 and partes[0].isdigit() and partes[1].isdigit():
                    goles_l = int(partes[0])
                    goles_v = int(partes[1])

                    if goles_l > goles_v:
                        tabla[local] += 3
                    elif goles_v > goles_l:
                        tabla[local] += 3
                    else:
                        tabla[local] += 1
                        tabla[visitante] += 1

                    print("Resultados registrados con exito")
                    print()
                else:
                    print("Formato de goles invalidos")
                    print()
            else:
                print("Formato de '-' invalido")
                print()
        else:
            print("Alguno de esos equipos no esta en la tabla")
            print()
