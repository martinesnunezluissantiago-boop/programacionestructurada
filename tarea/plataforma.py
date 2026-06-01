import logeo as tokemizar
class Plataforma:
    def __init__(self, nombre):
        self.nombre = nombre

    def autentificar(self, visitante):
        return tokemizar.tokemizar_visitante(visitante.nombre, visitante.apellido)
#funcion mostrar contenido
def mostrar_contenido():
    print("Mostrando contenido de la plataforma...")        