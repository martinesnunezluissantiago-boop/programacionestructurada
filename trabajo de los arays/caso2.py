alumnos = [
        {"nombre":"ana", "nota":18,"nota2": 16},
        {"nombre":"luis", "nota":9,"nota2": 14},
        {"nombre":"marta", "nota":15,"nota2": 17},
        {"nombre":"jose", "nota":10,"nota2": 11},
        {"nombre":"pedro", "nota":13,"nota2": 13},
        {"nombre":"rosa", "nota":12,"nota2": 12},
    ]
for alumno in alumnos:
    promedio = (alumno["nota"] + alumno["nota2"]) / 2
    if promedio > 13:
        print(f"{alumno['nombre']} : Aprobado")
    else:
    
            print(f"{alumno['nombre']} : desaprobado")

# cuanros alumnos aprobaron y cuantos desaprobaron  
aprobados = 0
desaprobados = 0
for alumno in alumnos:
    promedio = (alumno["nota"] + alumno["nota2"]) / 2
    if promedio > 13:
        aprobados += 1
    else:
        desaprobados += 1
        print(f"{alumno['nombre']} : desaprobado")

print(f"Alumnos aprobados: {aprobados}")
print(f"Alumnos desaprobados: {desaprobados}")
#Calcule el promedio general del salón utilizando los promedios individuales.
promedio_general = sum((alumno["nota"] + alumno["nota2"]) / 2 for alumno in alumnos) / len(alumnos)
print(f"Promedio general del salón: {promedio_general}")
# Determine quién obtuvo el promedio más alto y quién obtuvo el más bajo.
max_promedio = 0
min_promedio = float('inf')
mejor_alumno = ""
peor_alumno = ""

for alumno in alumnos:
    promedio = (alumno["nota"] + alumno["nota2"]) / 2
    if promedio > max_promedio:
        max_promedio = promedio
        mejor_alumno = alumno["nombre"]
    if promedio < min_promedio:
        min_promedio = promedio
        peor_alumno = alumno["nombre"]

print(f"El alumno con el promedio más alto es {mejor_alumno} con un promedio de {max_promedio}")
print(f"El alumno con el promedio más bajo es {peor_alumno} con un promedio de {min_promedio}")
# Muestre únicamente a los alumnos que necesitan recuperación e indique cuántos puntos les faltan en su promedio para llegar a 13.
print("\nAlumnos que necesitan recuperación:")
for alumno in alumnos:
    promedio = (alumno["nota"] + alumno["nota2"]) / 2
    if promedio < 13:
        puntos_faltantes = 13 - promedio
        print(f"{alumno['nombre']} : faltan {puntos_faltantes:.2f} puntos para llegar a 13")
        
        # Cuente cuántos estudiantes mejoraron de la primera a la segunda nota (nota2 > nota1).
        if alumno["nota2"] > alumno["nota"]:
            print(f"{alumno['nombre']} mejoró de la primera a la segunda nota.")