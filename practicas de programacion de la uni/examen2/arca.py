ventas=float(input("ingrese el monto total de las ventas: "))
if ventas <10000:
    descuento = 0
elif ventas >=10000 and ventas <=20000:
    descuento = 0.15
monto_descuento = ventas*descuento
monto_total = ventas - monto_descuento
print(f"El monto del descuento es de {monto_descuento} Bs")
print(f"El monto total a pagar es de {monto_total} Bs ")