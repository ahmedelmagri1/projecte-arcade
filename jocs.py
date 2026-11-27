import random


def janken():
    import robot

    maquina = robot.robot()
    opcions = ["pedra", "paper", "tisora"]

    # Triar el mode de joc
    while True:
        print()
        print("Mode de joc:")
        print("1. El primer que arribi a 3 victòries")
        print("2. Al millor de 5 rondes")
        mode = input("Tria el mode (1 o 2): ").strip()
        if mode == "1" or mode == "2":
            break
        print("Error: has d'escriure 1 o 2.")

    victories_jugador = 0
    victories_robot = 0
    ronda = 0

    while True:
        # Comprovar si la partida s'ha acabat
        if mode == "1":
            if victories_jugador == 3 or victories_robot == 3:
                break
        else:
            if ronda == 5 or victories_jugador == 3 or victories_robot == 3:
                break

        ronda = ronda + 1
        print()
        print("--- Ronda", ronda, "---")
        jugada = input("Escriu pedra, paper o tisora: ").strip().lower()

        if jugada not in opcions:
            print("Error: jugada no vàlida.")
            ronda = ronda - 1
            continue

        jugada_robot = maquina.playing()
        print("El robot ha tret:", jugada_robot)

        if jugada == jugada_robot:
            print("Empat!")
        elif (jugada == "pedra" and jugada_robot == "tisora") or \
             (jugada == "paper" and jugada_robot == "pedra") or \
             (jugada == "tisora" and jugada_robot == "paper"):
            print("Guanyes la ronda!")
            victories_jugador = victories_jugador + 1
        else:
            print("El robot guanya la ronda.")
            victories_robot = victories_robot + 1

        print("Marcador -> Tu:", victories_jugador, "| Robot:", victories_robot)

    print()
    if victories_jugador > victories_robot:
        print("Has guanyat la partida!")
    elif victories_robot > victories_jugador:
        print("El robot guanya la partida...")
    else:
        print("La partida ha acabat en empat.")


def nana():
    numero = random.randint(1, 100)
    intents = 0

    print()
    print("He pensat un número entre 1 i 100. Endevina'l!")

    while True:
        resposta = input("Digues un número: ").strip()

        if not resposta.isdigit():
            print("Error: has d'escriure un número.")
            continue

        intent = int(resposta)
        intents = intents + 1

        if intent > numero:
            print("Massa alt")
        elif intent < numero:
            print("Massa baix")
        else:
            print("Felicitats! Has endevinat el número", numero, "en", intents, "intents.")
            break