# Lista de productos en el inventario del restaurante
inventario = [
    {"producto": "Pollo", "kg": 10},
    {"producto": "Arroz", "kg": 2},
    {"producto": "Limón", "kg": 0.5},
    {"producto": "Papa", "kg": 20}
]

# Recorremos cada artículo usando 'item' en singular para no borrar la lista original
for item in inventario:
    # Verificamos si los kilogramos actuales son menores a 3
    if item["kg"] < 3:
        # Si cumple la condición, mostramos un mensaje de alerta en la consola
        print(f"¡ALERTA! Te queda poco {item['producto']} ({item['kg']} kg)")
