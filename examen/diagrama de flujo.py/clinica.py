#sistema de la clinica
#  # ==========================================================
# 1. DEFINICIÓN DE LAS CLASES (PACIENTE, RECEPCIONISTA, DOCTOR)
# ==========================================================

class Usuario:
    def __init__(self, nombre, dni):
        self.nombre = nombre
        self.dni = dni
        self.historial_medico = "Historial: El paciente goza de buena salud general."
        self.turno = None

class Recepcionista:
    def __init__(self, nombre):
        self.nombre = nombre
        # Simulamos una base de datos de DNI ya registrados en la clínica
        self.pacientes_registrados = ["12345678", "87654321", "11223344"]
        # Agenda médica: días de la semana ocupados
        self.dias_ocupados = ["lunes", "miercoles"]

    def verificar_registro(self, nombre_paciente, dni):
        print(f"\n[Recepción] {self.nombre} está buscando el DNI {dni} en el sistema...")
        
        if dni in self.pacientes_registrados:
            print(f"-> [Sistema]: ¡Paciente encontrado! Se ha recuperado la ficha de {nombre_paciente}.")
            return Usuario(nombre_paciente, dni)
        else:
            print(f"-> [Sistema]: El DNI {dni} NO está registrado.")
            print(f"-> [Recepción] {self.nombre}: 'No se preocupe, vamos a registrarlo ahora mismo.'")
            # Registramos al paciente en la "base de datos"
            self.pacientes_registrados.append(dni)
            nuevo_paciente = Usuario(nombre_paciente, dni)
            print(f"-> [Sistema]: Ficha médica generada con éxito para {nuevo_paciente.nombre}.")
            return nuevo_paciente

    def gestionar_agenda(self, paciente):
        print(f"\n[Recepción] {self.nombre}: '{paciente.nombre}, vamos a solicitar su cita médica.'")
        
        # Bucle para verificar disponibilidad (Reprogramar fecha)
        while True:
            fecha_deseada = input("¿Qué día desea su cita? (lunes a viernes): ").lower()
            
            if fecha_deseada in self.dias_ocupados:
                print(f"-> [Recepción] {self.nombre}: 'Lo siento, el {fecha_deseada} no hay disponibilidad. Debemos reprogramar.'")
            else:
                print(f"-> [Recepción] {self.nombre}: '¡Perfecto! El {fecha_deseada} está libre. Cita confirmada.'")
                paciente.turno = "Turno A-12"
                print(f"-> [Recepción]: Se le asigna el {paciente.turno}. Pase a la sala de consulta.")
                break # Rompe el bucle porque ya consiguió cita

class Doctor:
    def __init__(self, nombre):
        self.nombre = nombre

    def atender_consulta(self, paciente):
        print(f"\n--- CONSULTORIO DEL DR. {self.nombre} ---")
        print(f"[Doctor] {self.nombre} revisa el historial de {paciente.nombre}...")
        print(f"-> {paciente.historial_medico}")
        
        print(f"[Doctor] {self.nombre}: 'Procedo a realizar la revisión médica...'")
        diagnostico = "Resfriado leve debido al cambio de clima"
        print(f"-> [DIAGNÓSTICO FINAL]: {diagnostico}.")
        print("\n--- Fin de la atención médica ---")


# ==========================================================
# 2. EJECUCIÓN INTERACTIVA DEL FLUJO COMPLETO
# ==========================================================
print("=== BIENVENIDO AL SISTEMA INTERACTIVO DE LA CLÍNICA ===")

# Inicializamos al personal de la clínica
recepcionista = Recepcionista("Lucía")
doctor_simon = Doctor("Simón")

# 1. Llega el paciente y da sus datos
print("\n--- REGISTRO DE ENTRADA ---")
nombre_ingresado = input("Paciente, introduzca su nombre: ")
dni_ingresado = input("Introduce tu número de DNI: ")

# 2. ¿El paciente está registrado? (Busca ficha o registra)
paciente_actual = recepcionista.verificar_registro(nombre_ingresado, dni_ingresado)

# 3. Solicitar cita, ver agenda, disponibilidad y confirmar
recepcionista.gestionar_agenda(paciente_actual)

# 4. Atención médica (El doctor revisa historial y da diagnóstico)
doctor_simon.atender_consulta(paciente_actual)