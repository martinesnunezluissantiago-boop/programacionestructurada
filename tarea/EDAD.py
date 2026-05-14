
 
    from datetime import datetime
def calcular_edad_detallada(anio,mes,dia):
    hoy=datetime. now()
    nacimiento=datetime(anio,mes,dia)
    
    diferencia = hoy - nacimiento
    total_dias=diferencia.days
    
    anios=total_dias // 365
    sobrante_anios=total_dias % 365
    
    meses=sobrante_anios // 30
    sobrante_meses=sobrante_anios % 30
    
    semanas= sobrante_meses // 7
    dias= sobrante_meses % 7 
    
    return anios,meses,semanas,dias

print("--FECHA DE NACIMIENTO--")

a=int(input(" año de nacimiento:  "))
m=int(input("mes de nacimiento(1-12):  "))
d=int(input("dia de nacimiento:(1-31)  "))

resultado_a, resultado_m, resultado_s, resultado_d = calcular_edad_detallada(a, m, d)

print(f"\nResultado: Tienes {resultado_a} años, {resultado_m} meses, {resultado_s} semanas y {resultado_d} días.")