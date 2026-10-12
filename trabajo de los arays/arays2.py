# Lista de alumnos con sus respectivas notas
alumnos = [
    {"nombre": "Ana", "nota": 18},
    {"nombre": "Luis", "nota": 11},
    {"nombre": "Marta", "nota": 14},
    {"nombre": "José", "nota": 9}  # En Python, los números enteros no llevan un 0 a la izquierda
]

# RETO 1: Evaluar quién aprobó y quién desaprobó
print("--- ESTADO DE LOS ALUMNOS ---")
for alumno in alumnos:
    # Si la nota es 13 o más, está aprobado
    if alumno["nota"] >= 13:
        print(f"{alumno['nombre']} :aprobo")
    else:
        print(f"{alumno['nombre']} :desaprobado")

# RETO 2: Calcular el promedio de toda la clase

suma_notas = 0

# Sumamos las notas de cada alumno uno por uno
for alumno in alumnos:
    suma_notas += alumno["nota"]

# Dividimos la suma total entre la cantidad total de alumnos en la lista
promedio = suma_notas / len(alumnos)
print(f"El promedio de la clase es: {promedio}")

    