# ejercicio4_boveda.py

energia = 100
tiempo = 12
cerraduras = 0
alarma = False
forzar_seguidas = 0

while energia > 0 and tiempo > 0 and cerraduras < 3 and not alarma:
    print(f"Energia: {energia} Tiempo: {tiempo} Cerraduras: {cerraduras}")

    print("1.Forzar 2.Hackear 3.Descansar")
    op = input("Opción: ")

    if not op.isdigit():
        continue

    op = int(op)

    if op == 1:
        energia -= 20
        tiempo -= 2
        forzar_seguidas += 1

        if forzar_seguidas == 3:
            alarma = True
            print("Alarma activada!")
        else:
            cerraduras += 1

    elif op == 2:
        energia -= 10
        tiempo -= 3
        forzar_seguidas = 0

        for i in range(4):
            print("Hackeando...")

        cerraduras += 1

    elif op == 3:
        energia = min(100, energia + 15)
        tiempo -= 1
        forzar_seguidas = 0

if cerraduras == 3:
    print("VICTORIA")
else:
    print("DERROTA")
