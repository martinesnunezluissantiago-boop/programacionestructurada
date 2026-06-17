class Recepcionista:
    def __init__(self, nombre):
        self.nombre = nombre
        print(f"[Sistema] Recepcionista {self.nombre} creada con éxito.")

    def registrar_paciente(self, paciente):
        print(f"\n[Recepción] {self.nombre} ha registrado a {paciente.nombre} en el sistema.")

    def registrar_dni(self, paciente, dni):
        # Guardamos el DNI directamente en el objeto paciente para que no se pierda
        paciente.dni = dni
        print(f"[Recepción] {self.nombre} ha registrado el DNI {dni} para el paciente {paciente.nombre}.") 

    def agendar_cita(self, paciente, doctor, fecha):
        print(f"[Recepción] {self.nombre} ha agendado una cita para {paciente.nombre} con el Dr. {doctor} para el {fecha}.")

    # --- Lógica condicional: ¿Tiene cita o no? ---
    def verificar_cita(self, paciente, tiene_cita, doctor, fecha):
        print(f"\n[Recepción] {self.nombre} verifica si {paciente.nombre} tiene una cita programada...")
        
        if tiene_cita:
            print(f"-> [Recepción] {self.nombre}: 'Sí, usted tiene una cita con el Dr. {doctor}.'")
            # Si tiene cita, se procede a su atención
            self.generar_ficha_paciente(paciente)
            self.asignar_numero_turno(paciente, "A-42")
            self.informar_tiempo_espera(paciente, 15)
        else:
            print(f"-> [Recepción] {self.nombre}: 'Lo siento, no encuentro su cita en el sistema.'")
            print(f"-> [Recepción] {self.nombre} le informa a {paciente.nombre} que debe agendar una cita antes de ser atendido.")
            # Le agenda una cita de inmediato
            self.agendar_cita(paciente, doctor, fecha)

    def generar_ficha_paciente(self, paciente):
        print(f"[Recepción] {self.nombre} ha generado la ficha médica para el paciente {paciente.nombre}.")    

    def asignar_numero_turno(self, paciente, turno):
        paciente.turno = turno # Le asignamos el turno al paciente
        print(f"[Recepción] {self.nombre} ha asignado el número de turno {turno} para el paciente {paciente.nombre}.")

    def informar_tiempo_espera(self, paciente, tiempo):
        print(f"[Recepción] {self.nombre} informa a {paciente.nombre} que su tiempo de espera estimado es de {tiempo} minutos.")

    def llamar_y_dirigir_paciente(self, paciente):
        print(f"\n[Sala de Espera] {self.nombre} llama a {paciente.nombre} por su número de turno ({paciente.turno}).")   
        print(f"[Sala de Espera] {self.nombre} informa a {paciente.nombre} que es su turno y lo dirige a la sala de consulta.")

    def finalizar_atencion(self, paciente, necesita_medicamentos, detalle): 
        print(f"\n--- Salida: Atendido por {self.nombre} ---")
        if necesita_medicamentos:
            print(f"[Recepción] {self.nombre} informa a {paciente.nombre} que debe pasar por farmacia por: {detalle}.")
        else:
            print(f"[Recepción] {self.nombre} le recuerda a {paciente.nombre} que su diagnóstico fue un resfriado leve.")
            print(f"[Recepción] {self.nombre} le entrega las recomendaciones para su recuperación: '{detalle}'")
            # Simulamos que ya tenemos la clase Usuario creada antes
class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre
        self.dni = None
        self.turno = None

# 1. Creamos al personal y al paciente
recepcionista_lucia = Recepcionista("Lucía")
paciente_luis = Usuario("luis")

# 2. El paciente llega a recepción
recepcionista_lucia.registrar_paciente(paciente_luis)
recepcionista_lucia.registrar_dni(paciente_luis, "70949555")

# 3. La recepcionista verifica la cita (Prueba cambiando True por False)
tiene_cita_hoy = True
recepcionista_lucia.verify_cita = recepcionista_lucia.verificar_cita(
    paciente=paciente_luis, 
    tiene_cita=tiene_cita_hoy, 
    doctor="Simón", 
    fecha="Hoy a las 10:30 AM"
)

# 4. Pasa el tiempo de espera y lo llaman al consultorio
if tiene_cita_hoy:
    recepcionista_lucia.llamar_y_dirigir_paciente(paciente_luis)
    
    # 5. El paciente sale del doctor y regresa a recepción a despedirse
    # Cambia a True si el doctor le dio medicamentos, False si solo le dio recomendaciones
    necesita_remedios = False 
    
    if necesita_remedios:
        recepcionista_lucia.finalizar_atencion(paciente_luis, necesita_medicamentos=True, detalle="Antigripal")
    else:
        recepcionista_lucia.finalizar_atencion(paciente_luis, necesita_medicamentos=False, detalle="Tomar té caliente y descansar por 3 días")