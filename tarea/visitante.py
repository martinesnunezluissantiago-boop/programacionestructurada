import logeo as autentificar
class Visitante:
    def __init__(self, nombre, apellido, edad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad

    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Apellido: {self.apellido}")
        print(f"Edad: {self.edad}")

    def autentificar(self):
        return autentificar.autentificar_visitante(self.nombre, self.apellido)
    