ventas_hoy=[
    {"mesa":1,"total":150,"metodo":"yape","descuento":10},
    {"mesa":2,"total":80,"metodo":"efectivo","descuento":0},
    {"mesa":3,"total":220,"metodo":"tarjeta","descuento":20},   
    {"mesa":4,"total":45,"metodo":"yape","descuento":0},
    {"mesa":5,"total":180,"metodo":"efectivo","descuento":15},
    {"mesa":6,"total":95,"metodo":"tarjeta","descuento":5},
    {"mesa":7,"total":300,"metodo":"yape","descuento":30},
]
#monto total con el descuento
for venta in ventas_hoy:
    total_final = venta["total"] - venta["descuento"]
    print(f"Mesa {venta['mesa']} : Total Original S/. {venta['total']}, descuento S/. {total_final}")
    
#monto total con el descuento solo efectivo 
for venta in ventas_hoy:
    if venta["metodo"] == "efectivo":
        total_final = venta["total"] - venta["descuento"]
        print("pago en efectivo")
        print(total_final)
#cuantas mesas utilizaron yape y ttotal de pago
yape_count = 0
yape_total = 0
for venta in ventas_hoy:    
    if venta["metodo"] == "yape":
        yape_count += 1
        yape_total += venta["total"] - venta["descuento"]
print(f"Mesas que utilizaron Yape: {yape_count}")
print(f"Total de pagos en Yape: S/. {yape_total}")
#cuantas mesas utilizaron tarjeta y total de pago
tarjeta_count = 0   
tarjeta_total = 0
for venta in ventas_hoy:    
    if venta["metodo"] == "tarjeta":
        tarjeta_count += 1
        tarjeta_total += venta["total"] - venta["descuento"]
print(f"Mesas que utilizaron Tarjeta: {tarjeta_count}")
print(f"Total de pagos en Tarjeta: S/. {tarjeta_total}")
#cuantes mesas utilizaron efectivo y total de pago
efectivo_count = 0
efectivo_total = 0
for venta in ventas_hoy:    
    if venta["metodo"] == "efectivo":
        efectivo_count += 1
        efectivo_total += venta["total"] - venta["descuento"]
print(f"Mesas que utilizaron Efectivo: {efectivo_count}")
print(f"Total de pagos en Efectivo: S/. {efectivo_total}")

mayor_monto = 0
for venta in ventas_hoy:
    total_final = venta["total"] - venta["descuento"]
    if total_final > mayor_monto:
        mayor_monto = total_final
        mesa_mayor = venta["mesa"]
print(f"La mesa con el mayor monto de pago es la {mesa_mayor} con un total de S/. {mayor_monto}")

#mesas que cuyo monto de pago fue mayor a 150 y cuantas mesas fueron
mesas_mayor_150 = []
for venta in ventas_hoy:
    total_final = venta["total"] - venta["descuento"]
    if total_final > 150:
        mesas_mayor_150.append(venta["mesa"])
print(f"Mesas con pago mayor a 150: {mesas_mayor_150}")
print(f"Cantidad de mesas con pago mayor a 150: {len(mesas_mayor_150)}")    
#Calcule el promedio realmente cobrado por mesa e indique si el ingreso total alcanza la meta del día de S/ 1,000; muestre el exceso o faltante

total_cobrado = sum(venta["total"] - venta["descuento"] for venta in ventas_hoy)
promedio_cobrado = total_cobrado / len(ventas_hoy) if ventas_hoy else 0
meta_dia = 1000
diferencia = total_cobrado - meta_dia

print(f"Promedio realmente cobrado por mesa: S/. {promedio_cobrado:.2f}")
print(f"Total realmente cobrado: S/. {total_cobrado}")
if diferencia > 0:
    print(f"Exceso respecto a la meta: S/. {diferencia}")
else:
    print(f"Faltante para alcanzar la meta: S/. {abs(diferencia)}")