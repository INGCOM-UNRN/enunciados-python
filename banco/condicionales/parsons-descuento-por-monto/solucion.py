monto = int(input("Monto de compra: "))
if monto > 1000:
    descuento = monto * 0.10
    total = monto - descuento
else:
    total = monto
print("Total a pagar:", total)
