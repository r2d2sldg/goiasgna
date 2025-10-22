import random

def mostrar_menu_principal():
    print("\n--- Menú Principal ---")
    print("1. Reglas")
    print("2. Jugar Piedra, Papel o Tijera")
    print("0. Salir")

def mostrar_reglas():
    print("reglas:")
    print("Piedra vence a Tijera")
    print("Tijera vence a Papel")
    print("Papel vence a Piedra")

def mostrar_submenu_piedra_papel_tijera():
    print("\n--- Piedra papel y tijera ---")
    print("1 - piedra")
    print("2 - papel")
    print("3 - tijera")
    print("0 - salir")

def jugar_piedra_papel_tijera():
    ganadas_usu=0
    ganadas_cpu=0
    opciones = ['piedra', 'papel', 'tijera']
    contador_ronda=1
    print("¡Arranca el juego!")
    
    while contador_ronda <=3:
        mostrar_submenu_piedra_papel_tijera()
        eleccion= input("elegi una opcion: ")

        if eleccion in ["1", "2", "3"]:
            jugador = opciones[int(eleccion) - 1]
            cpu = random.choice(opciones)
            print(f"Elegiste: {jugador}")
            print(f"La cpu eligió: {cpu}")

            resultado = resultado_juego(jugador, cpu)
            print(resultado)

            if resultado == "Ganaste":
                ganadas_usu += 1
            elif resultado == "Perdiste":
                ganadas_cpu += 1
            contador_ronda += 1
        elif eleccion == "0":
            print("Saliste del juego.")
            break
        else:
            print("Opción inválida, probá de nuevo.")
    if ganadas_usu + ganadas_cpu > 0:
     print(f"Marcador final -> Vos: {ganadas_usu} | Cpu: {ganadas_cpu}")


    
def resultado_juego(jugador, cpu):
    if jugador == cpu:
        return "Empate"
    elif (jugador == 'piedra' and cpu == 'tijera') or (jugador == 'papel' and cpu == 'piedra') or (jugador == 'tijera'and cpu == 'papel'):
        return "Ganaste"
    else:
        return "Perdiste"

    
while True:
    mostrar_menu_principal()
    opcion = input("Elegí una opción: ")

    if opcion == "1":
        mostrar_reglas()
    elif opcion == "2":
        jugar_piedra_papel_tijera()
    elif opcion == "0":
        print("Adios")
        break
    else:
        print("Opción inválida.")
