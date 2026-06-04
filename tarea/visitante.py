import logeo as autentificar
class Visitante:
    def __init__(self, visitante,contraseña):
        self.usuario = visitante
        self.contraseña = contraseña

    def mostrar_informacion(self):
        print(f"Usuario: {self.usuario}")

    def autentificar(self):
        return autentificar.autentificar_visitante(self.usuario, self.contraseña)
    token = autentificar.tokenizar(visitante.usuario)
    if token:
            print(f"Token generado: {token}")
    else:
            print("No se pudo generar el token.")
    usuario = input("Ingrese su usuario: ")
contraseña = input("Ingrese su contraseña: ")
visitante = Visitante(usuario, contraseña)  
token = autentificar.tokenizar(visitante.usuario)