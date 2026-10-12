inventario=[
    {"producto":"pollo", "kg":4, "minimo":8,"precio":13},
    {"producto":"arroz", "kg":7, "minimo":6,"precio":5},
    {"producto":"papa", "kg":0, "minimo":5,"precio":3},
    {"producto":"limon", "kg":2, "minimo":5,"precio":7},
    {"producto":"harina", "kg":9, "minimo":9,"precio":4},
    {"producto":"azucar", "kg":1, "minimo":4,"precio":5}
];
presupuesto=90
for item in inventario: 
    if item["kg"] > 5:
        print(f"{item["producto"]} : suficiente")
    else:
        if item["kg"] < 5:  
            print(f"{item["producto"]} :reponer")
if item["kg"] >= 0:     
            print(f"{item["producto"]} : agotado")
        


# Para los productos agotados o por reponer, calcule los kilogramos faltantes y el costo de reposición (faltante × precio por kg).
for item in inventario:
    if item["kg"] < item["minimo"]:
        faltante = item["minimo"] - item["kg"]
        costo_reposicion = faltante * item["precio"]
        print(f"{item['producto']} : faltante {faltante} kg, costo de reposición S/. {costo_reposicion}")
        

#Calcule el costo total de completar todos los mínimos y la cantidad de productos que necesitan compra.
costo_total = 0
productos_a_comprar = 0

for item in inventario:
    if item["kg"] < item["minimo"]:
        faltante = item["minimo"] - item["kg"]
        costo_reposicion = faltante * item["precio"]
        costo_total += costo_reposicion
        productos_a_comprar += 1

print(f"Costo total de completar todos los mínimos: S/. {costo_total}")
print(f"Cantidad de productos que necesitan compra: {productos_a_comprar}")
#Compare el costo total con el presupuesto y muestre cuánto sobra o cuánto falta para comprar todo.
if costo_total > presupuesto:
    faltante_presupuesto = costo_total - presupuesto
    print(f"Falta S/. {faltante_presupuesto} para comprar todo.")
else:
    sobra_presupuesto = presupuesto - costo_total
    print(f"Sobra S/. {sobra_presupuesto} después de comprar todo.")
    
    #Identifique el producto cuya reposición tiene el costo más alto (muestre el nombre y el costo).
    max_costo = 0
    producto_caro = ""
    for item in inventario:
        if item["kg"] < item["minimo"]:
            faltante = item["minimo"] - item["kg"]
            costo_reposicion = faltante * item["precio"]
            if costo_reposicion > max_costo:
                max_costo = costo_reposicion
                producto_caro = item['producto']
    print(f"El producto con la reposición más costosa es {producto_caro} con un costo de S/. {max_costo}")      