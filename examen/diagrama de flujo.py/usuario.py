#usuario
#El usuario ingresa a la clinica y se registra en el sistema
class Usuario:
    def __init__(self, nombre, edad, genero):
        self.nombre = nombre
        self.edad = edad
        self.genero = genero
        print(f"\n[Sistema] Usuario {self.nombre} creado con éxito.")

    def registrarse(self):
        print(f"{self.nombre} se ha registrado en el sistema de la clínica.")

    def agendar_cita(self, doctor, fecha):
        print(f"{self.nombre} ha agendado una cita con el Dr. {doctor} para el {fecha}.")  

    def esperar_turno(self):
        print(f"{self.nombre} está esperando su turno en la sala de espera.")        

    def recibir_diagnostico(self, diagnostico):
        print(f"{self.nombre} ha recibido el diagnóstico: '{diagnostico}'") 

    def finalizar_consulta(self, necesita_medicamentos, detalle):
        if necesita_medicamentos:
            print(f"\n[Acción Paciente] -> {self.nombre} recibe la receta médica.")
            print(f"[Acción Paciente] -> {self.nombre} va a la farmacia por: {detalle}.")
        else:
            print(f"\n[Acción Paciente] -> {self.nombre} NO necesita medicamentos.")
            print(f"[Acción Paciente] -> {self.nombre} guardó las siguientes recomendaciones: '{detalle}'")



#  DATOS AL USUARIO

print("--- BIENVENIDO AL REGISTRO DE LA CLÍNICA ---")

# Usamos input() para capturar lo que el usuario escriba
nombre_ingresado = input("Introduce tu nombre: ")
edad_ingresada = int(input("Introduce tu edad: ")) # Convertimos a entero (número)
genero_ingresado = input("Introduce tu género (Masculino/Femenino/): ")

# Creamos el objeto paciente usando las variables que acabamos de recibir
paciente = Usuario(nombre_ingresado, edad_ingresada, genero_ingresado)

# --- Simulación del proceso ---
paciente.registrarse()
paciente.agendar_cita("Simón", "18 de Junio")
paciente.esperar_turno()
paciente.recibir_diagnostico("Resfriado leve")

# Preguntamos también por consola si necesita medicamentos
respuesta_medicos = input("\n¿El doctor te recetó medicamentos? (si/no): ").lower()

if respuesta_medicos == "si":
    paciente.finalizar_consulta(necesita_medicamentos=True, detalle="Antigripal cada 12 horas")
else:
    paciente.finalizar_consulta(necesita_medicamentos=False, detalle="Tomar té caliente y descansar")