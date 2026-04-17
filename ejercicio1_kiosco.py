# ejercicio1_kiosco.py

while True:
    cliente = input("Cliente: ")
    if cliente.isalpha():
        break
    print("Error: solo letras.")

while True:
    cantidad = input("Cantidad de productos: ")
    if cantidad.isdigit() and int(cantidad) > 0:
        cantidad = int(cantidad)
        break
    print("Error: número válido mayor a 0.")

total_sin = 0
total_con = 0

for i in range(1, cantidad + 1):
    while True:
        precio = input(f"Producto {i} - Precio: ")
        if precio.isdigit():
            precio = int(precio)
            break
        print("Error: solo números.")

    while True:
        desc = input("Descuento (S/N): ").lower()
        if desc in ["s", "n"]:
            break
        print("Error: ingrese S o N.")

    total_sin += precio

    if desc == "s":
        precio_desc = precio * 0.9
    else:
        precio_desc = precio

    total_con += precio_desc

ahorro = total_sin - total_con
promedio = total_con / cantidad

print(f"Total sin descuentos: ${total_sin}")
print(f"Total con descuentos: ${total_con:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")
