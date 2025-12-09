precio1 = float(input("Ingrese el precio del Producto 1: "))
precio2 = float(input("Ingrese el precio del Producto 2: "))
precio3 = float(input("Ingrese el precio del Producto 3: "))

TASA_IGV = 0.18

subtotal = precio1 + precio2 + precio3

monto_igv = subtotal * TASA_IGV

monto_total = subtotal + monto_igv

print(f"Subtotal: S/. {subtotal}")
print(f"IGV (18%): S/. {monto_igv}")
print(f"Monto Total a pagar: S/. {monto_total}")