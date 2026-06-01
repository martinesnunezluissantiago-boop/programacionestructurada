#funcion aunteticar 
def autenticar(usuario, contraseña):
    # Aquí iría la lógica para autenticar al usuario
    if usuario == "admin" and contraseña == "1234":
        return True
    else:
        return False 
#funcion tokemisar
def tokenizar(usuario):
   if usuario == "admin":
       return "token12345"
   else:       return None      
#funcion alerta 
def alerta(mensaje):
    if mensaje:
        print("Alerta: " + mensaje) 

#funcion redirigir
def redirigir(url):
    print("Redirigiendo a: " + url)