ventas= float(input("ingrese monto total de las ventas:"))
if ventas < 10000:
    descuento = 0
elif ventas >= 10000 and ventas <= 20000:
    descuento = 0.1
elif ventas >= 20000 and ventas <= 30000:
    descuento = 0.15
elif ventas > 30000:
    descuento = 0.2
monto_descuento= ventas * descuento
monto_total= ventas - monto_descuento
print(f"el descuento es de {monto_descuento} bs")
print(f"El monto total a pagar es de {monto_total}")