# Registro de las comandas de las mesas atendidas hoy
ventas_hoy = [
    {"mesa": 1, "total": 120, "metodo": "yape"},
    {"mesa": 2, "total": 85, "metodo": "efectivo"},
    {"mesa": 3, "total": 45, "metodo": "yape"},
    {"mesa": 4, "total": 200, "metodo": "tarjeta"}
]

# Creamos variables en 0 para acumular el dinero de cada método de pago
total_yape = 0
total_efectivo = 0
total_tarjeta = 0

# Recorremos cada una de las ventas de las mesas
for venta in ventas_hoy:
    # Si el método de pago coincide, sumamos el dinero a su respectivo acumulador
    if venta["metodo"] == "yape":
        total_yape += venta["total"]
    elif venta["metodo"] == "efectivo":
        total_efectivo += venta["total"]
    elif venta["metodo"] == "tarjeta":
        total_tarjeta += venta["total"]

# RETO 1: La venta total del día es la suma de todas las categorías
venta_total_dia = total_yape + total_efectivo + total_tarjeta

# Mostramos los resultados finales ordenados en la consola
print(f"Venta Total del Día: S/. {venta_total_dia}")
print(" Desglose por Método de Pago ")
print(f"Yape: {total_yape}")
print(f"Efectivo: {total_efectivo}")
print(f"Tarjeta: {total_tarjeta}")
