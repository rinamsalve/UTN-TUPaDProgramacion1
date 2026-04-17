# ejercicio2_login.py

usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False

while intentos < 3:
    usuario = input(f"Intento {intentos+1}/3 - Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        acceso = True
        print("Acceso concedido.")
        break
    else:
        print("Error: credenciales inválidas.")
        intentos += 1

if not acceso:
    print("Cuenta bloqueada.")
else:
    while True:
        print("1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")

        opcion = input("Opción: ")

        if not opcion.isdigit():
            print("Error: ingrese un número válido.")
            continue

        opcion = int(opcion)

        if opcion < 1 or opcion > 4:
            print("Error: opción fuera de rango.")
            continue

        if opcion == 1:
            print("Inscripto")

        elif opcion == 2:
            while True:
                nueva = input("Nueva clave: ")
                if len(nueva) < 6:
                    print("Error: mínimo 6 caracteres.")
                    continue

                confirm = input("Confirmar clave: ")
                if nueva == confirm:
                    clave_correcta = nueva
                    print("Clave actualizada.")
                    break
                else:
                    print("Error: no coinciden.")

        elif opcion == 3:
            print("¡Seguí así, vas muy bien!")

        elif opcion == 4:
            break
