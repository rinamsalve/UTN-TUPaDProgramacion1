# ejercicio3_agenda.py

while True:
    operador = input("Nombre operador: ")
    if operador.isalpha():
        break
    print("Error.")

lunes1 = lunes2 = lunes3 = lunes4 = ""
martes1 = martes2 = martes3 = ""

while True:
    print("1.Reservar 2.Cancelar 3.Ver día 4.Resumen 5.Salir")
    op = input("Opción: ")

    if not op.isdigit():
        print("Error.")
        continue

    op = int(op)

    if op == 1:
        dia = input("Día (1=Lunes, 2=Martes): ")

        while not dia.isdigit() or int(dia) not in [1,2]:
            dia = input("Error. Día: ")

        while True:
            nombre = input("Paciente: ")
            if nombre.isalpha():
                break
            print("Error.")

        if int(dia) == 1:
            if lunes1 == "":
                lunes1 = nombre
            elif lunes2 == "":
                lunes2 = nombre
            elif lunes3 == "":
                lunes3 = nombre
            elif lunes4 == "":
                lunes4 = nombre
            else:
                print("Lunes lleno")

        else:
            if martes1 == "":
                martes1 = nombre
            elif martes2 == "":
                martes2 = nombre
            elif martes3 == "":
                martes3 = nombre
            else:
                print("Martes lleno")

    elif op == 5:
        break
