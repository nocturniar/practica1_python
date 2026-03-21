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
