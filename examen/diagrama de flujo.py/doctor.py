
# 1. DEFINICIÓN DE TODAS LAS CLASES UNIFICADAS


class Usuario:
    def __init__(self, nombre, dni):
        self.nombre = nombre
        self.dni = dni
        self.historial_medico = "Historial: Paciente con alergia estacional leve en 2025. Resto normal."
        self.turno = None


class Recepcionista:
    def __init__(self, nombre):
        self.nombre = nombre
        self.pacientes_registrados = ["12345678", "87654321"]
        self.dias_ocupados = ["lunes", "miercoles"]

    def verificar_registro(self, nombre_paciente, dni):
        print(f"\n[Recepción] {self.nombre} busca el DNI {dni} en el sistema...")
        if dni in self.pacientes_registrados:
            print(f"-> [Sistema]: ¡Paciente encontrado! Ficha médica recuperada.")
            return Usuario(nombre_paciente, dni)
        else:
            print(f"-> [Sistema]: El DNI {dni} no existe.")
            print(f"-> [Recepción] {self.nombre}: 'Crearemos su ficha ahora mismo.'")
            self.pacientes_registrados.append(dni)
            return Usuario(nombre_paciente, dni)

    def gestionar_agenda(self, paciente):
        while True:
            fecha = input("\n¿Qué día desea su cita? (lunes a viernes): ").lower()
            if fecha in self.dias_ocupados:
                print(f"-> [Recepción] {self.nombre}: 'El {fecha} está lleno. Debemos reprogramar.'")
            else:
                print(f"-> [Recepción] {self.nombre}: '¡Cita confirmada para el {fecha}!'")
                paciente.turno = "Turno M-04"
                print(f"-> [Recepción]: Su turno es {paciente.turno}. Pase a la sala de espera.")
                break


class Doctor:
    def __init__(self, nombre):
        self.nombre = nombre

    def atender_consulta(self, paciente):
        print(f"\n--- CONSULTORIO DEL DR. {self.nombre} ---")
        print(f"[Doctor] {self.nombre} revisa el historial de {paciente.nombre}...")
        print(f"-> {paciente.historial_medico}")
        
        print(f"[Doctor] {self.nombre}: 'Procedo a realizar la revisión médica...'")
        diagnostico = "Resfriado leve"  
        print(f"-> [DIAGNÓSTICO FINAL]: {diagnostico}.")
        return diagnostico # Devolvemos el diagnóstico para usarlo después

    def emitir_tratamiento(self, paciente, necesita_medicamentos):
        if necesita_medicamentos:
            medicamentos = "Paracetamol 500mg e Ibuprofeno"
            print(f"\n[Doctor] {self.nombre} escribe receta: '{medicamentos}' para {paciente.nombre}.")
            print(f"-> [Acción Paciente]: {paciente.nombre} va a la farmacia de la clínica.")
        else:
            recomendaciones = "Descansar el fin de semana y tomar líquidos calientes."
            print(f"\n[Doctor] {self.nombre} da recomendaciones: '{recomendaciones}'")
            print(f"-> [Acción Paciente]: {paciente.nombre} se retira a casa a descansar.")



# 2. PRUEBA EN VIVO DEL SISTEMA COMPLETO

print("=== SISTEMA INTEGRADO DE LA CLÍNICA ===")

# Inicializamos trabajadores
recepcionista_lucia = Recepcionista("Lucía")
doctor_simon = Doctor("Simón")

# Paso 1: Ingreso de datos del paciente
nombre_p = input("Nombre del paciente: ")
dni_p = input("Número de DNI: ")

# Paso 2: Recepcionista procesa registro y agenda
paciente_actual = recepcionista_lucia.verificar_registro(nombre_p, dni_p)
recepcionista_lucia.gestionar_agenda(paciente_actual)

# Paso 3: El doctor atiende al paciente usando tu método
doctor_simon.atender_consulta(paciente_actual)

# Paso 4: Cierre de la consulta con condicionales
respuesta_medicina = input("\n¿El paciente requiere medicamentos según el doctor? (si/no): ").lower()
if respuesta_medicina == "si":
    doctor_simon.emitir_tratamiento(paciente_actual, necesita_medicamentos=True)
else:
    doctor_simon.emitir_tratamiento(paciente_actual, necesita_medicamentos=False)

print("\n=== Simulación finalizada con éxito ===")
