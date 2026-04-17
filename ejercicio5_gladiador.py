# ejercicio5_gladiador.py

while True:
    nombre = input("Nombre del Gladiador: ")
    if nombre.isalpha():
        break
    print("Error: solo letras")

vida_jugador = 100
vida_enemigo = 100
pociones = 3

while vida_jugador > 0 and vida_enemigo > 0:

    print(f"{nombre} HP:{vida_jugador} vs Enemigo HP:{vida_enemigo}")

    print("1.Ataque 2.Rafaga 3.Curar")
    op = input("Opción: ")

    if not op.isdigit():
        print("Error")
        continue

    op = int(op)

    if op not in [1,2,3]:
        print("Error")
        continue

    if op == 1:
        daño = 15
        if vida_enemigo < 20:
            daño *= 1.5
        vida_enemigo -= daño
        print(f"Daño: {daño}")

    elif op == 2:
        for i in range(3):
            vida_enemigo -= 5
            print("Golpe 5")

    elif op == 3:
        if pociones > 0:
            vida_jugador += 30
            pociones -= 1
        else:
            print("Sin pociones")

    if vida_enemigo > 0:
        vida_jugador -= 12
        print("Enemigo ataca 12")

if vida_jugador > 0:
    print("VICTORIA")
else:
    print("DERROTA")
