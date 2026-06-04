import sys
import os

# Asegurar que encuentre logeo.py aunque esté una carpeta atrás
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from datetime import datetime
import logeo  # <-- Tu módulo de logeo

# --- CONFIGURACIÓN DE RUTAS DIRECTAS ---
# Usamos la carpeta base donde sabemos seguro que están tus archivos
CARPETA_BASE = r"C:\Users\PC-02\Documents\tkinder"
RUTA_LOGO1 = os.path.join(CARPETA_BASE, "logo.png")
RUTA_LOGO2 = os.path.join(CARPETA_BASE, "logo2.png")

# ---------------- VENTANA ----------------
ventana = tk.Tk()
ventana.title("Sistema Académico")

ancho = 400
alto = 700

pantalla_ancho = ventana.winfo_screenwidth()
pantalla_alto = ventana.winfo_screenheight()

x = (pantalla_ancho // 2) - (ancho // 2)
y = (pantalla_alto // 2) - (alto // 2)

ventana.geometry(f"{ancho}x{alto}+{x}+{y}")
ventana.configure(bg="#dfe6ee")
ventana.resizable(False, False)

# ---------------- CONTENEDOR ----------------
frame = tk.Frame(
    ventana,
    bg="white",
    width=380,
    height=650
)
frame.pack_propagate(False) 
frame.place(relx=0.5, rely=0.5, anchor="center")


# ---------------- NUEVA PANTALLA (ÉXITO) ----------------
def mostrar_pantalla_bienvenida(token_usuario):
    hora_ingreso = datetime.now().strftime("%H:%M:%S")

    # Limpiamos el login
    for widget in frame.winfo_children():
        widget.destroy()

    # Intentar cargar logo2
    try:
        img_exito = Image.open(RUTA_LOGO2)
        img_exito = img_exito.resize((200, 200)) 
        
        global logo_bienvenida
        logo_bienvenida = ImageTk.PhotoImage(img_exito)

        label_imagen_exito = tk.Label(frame, image=logo_bienvenida, bg="white")
        label_imagen_exito.pack(pady=(30, 10))
    except Exception:
        label_error_img = tk.Label(frame, text="[Logo de bienvenida no encontrado]", bg="white", fg="red")
        label_error_img.pack(pady=20)

    # Estado
    texto_estado = tk.Label(
        frame,
        text="✔ Contraseña Correcta",
        font=("Arial", 12, "bold"),
        bg="white",
        fg="#2e7d32"
    )
    texto_estado.pack(pady=5)

    # Bienvenida
    texto_bienvenida = tk.Label(
        frame,
        text="¡Acceso Concedido!",
        font=("Montserrat", 20, "bold"),
        bg="white",
        fg="#0d3b8c"
    )
    texto_bienvenida.pack(pady=10)

    # Cuadro de datos
    info_frame = tk.LabelFrame(
        frame, 
        text=" Datos de la Sesión ", 
        font=("Arial", 10, "bold"), 
        bg="white", 
        fg="gray",
        bd=2,
        relief="groove"
    )
    info_frame.pack(pady=20, padx=20, fill="x")

    lbl_hora = tk.Label(
        info_frame, 
        text=f"Hora de ingreso: {hora_ingreso}", 
        font=("Arial", 11), 
        bg="white", 
        fg="#333333"
    )
    lbl_hora.pack(pady=5, anchor="w", padx=10)

    lbl_token = tk.Label(
        info_frame, 
        text=f"Token Dinámico: {token_usuario}", 
        font=("Arial", 11, "bold"), 
        bg="white", 
        fg="#e65100", 
        wraplength=300, 
        justify="left"
    )
    lbl_token.pack(pady=5, anchor="w", padx=10)


# ---------------- LOGO INICIAL ----------------
try:
    imagen = Image.open(RUTA_LOGO1)
    imagen = imagen.resize((180, 180))
    logo = ImageTk.PhotoImage(imagen)
    
    label_logo = tk.Label(frame, image=logo, bg="white")
    label_logo.pack(pady=20)
except Exception:
    # Si no encuentra la imagen, muestra una alerta de texto pero CONTINÚA dibujando el resto
    label_error_logo = tk.Label(frame, text="[Imagen logo.png no encontrada]", font=("Arial", 10, "italic"), bg="white", fg="red")
    label_error_logo.pack(pady=10)

# ---------------- TITULO ----------------
titulo = tk.Label(
    frame,
    text="Bienvenido",
    font=("Montserrat", 24, "bold"),
    bg="white",
    fg="#0d3b8c"
)
titulo.pack(pady=10)

subtitulo = tk.Label(
    frame,
    text="Inicia sesión para continuar",
    font=("Arial", 11),
    bg="white",
    fg="gray"
)
subtitulo.pack(pady=5)

# ---------------- USUARIO ----------------
label_usuario = tk.Label(
    frame,
    text="Usuario",
    font=("Arial", 12, "bold"),
    bg="white",
    fg="#0d3b8c"
)
label_usuario.pack(pady=(20, 5))

entry_usuario = tk.Entry(
    frame,
    font=("Arial", 13),
    width=25,
    bd=2,
    relief="groove"
)
entry_usuario.pack(ipady=6)

# ---------------- PASSWORD ----------------
label_password = tk.Label(
    frame,
    text="Contraseña",
    font=("Arial", 12, "bold"),
    bg="white",
    fg="#0d3b8c"
)
label_password.pack(pady=(15, 5))

entry_password = tk.Entry(
    frame,
    font=("Arial", 13),
    width=25,
    show="*",
    bd=2,
    relief="groove"
)
entry_password.pack(ipady=6)


# ---------------- LOGIN ----------------
def login():
    usuario = entry_usuario.get()
    password = entry_password.get()

    # Validamos con las credenciales que pide tu archivo logeo.py
    if usuario == "admin" and password == "1234":
        token_generado = logeo.tokenizar(usuario)
        messagebox.showinfo("Acceso", "Bienvenido al sistema")
        mostrar_pantalla_bienvenida(token_generado) 
    else:
        messagebox.showerror("Error", "Datos incorrectos")

# ---------------- BOTON ----------------
boton_login = tk.Button(
    frame,
    text="INGRESAR",
    font=("Arial", 13, "bold"),
    bg="#0d3b8c",
    fg="white",
    activebackground="#154fb5",
    activeforeground="white",
    width=20,
    height=2,
    bd=0,
    cursor="hand2",
    command=login
)
boton_login.pack(pady=30)

# ---------------- FOOTER ----------------
footer = tk.Label(
    frame,
    text="I.E.S.T.P. San José Marello - Huaraz",
    font=("Arial", 9),
    bg="white",
    fg="gray"
)
footer.pack(side="bottom", pady=15)

# ---------------- MAIN ----------------
ventana.mainloop()