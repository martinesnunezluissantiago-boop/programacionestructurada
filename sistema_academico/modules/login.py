"""
Módulo de Login
Interfaz de autenticación mejorada
"""
import tkinter as tk
from tkinter import messagebox
import random
from datetime import datetime
from modules.styles import Theme
from modules.utils import Utils
from modules.database import DatabaseManager

class LoginWindow:
    """Ventana de login profesional"""
    
    def __init__(self, callback_on_success=None):
        """
        Inicializa la ventana de login
        callback_on_success: función a llamar cuando el login es exitoso
        """
        self.callback = callback_on_success
        self.db = DatabaseManager()
        self.usuario_autenticado = None
        self.token = None
        
        self.ventana = tk.Tk()
        self.ventana.title("Sistema Académico - Login")
        self.ventana.resizable(False, False)
        
        # Tamaño de la ventana
        ancho = 500
        alto = 600
        
        # Centrar ventana
        Utils.centrar_ventana(self.ventana, ancho, alto)
        
        # Fondo
        self.ventana.configure(bg=Theme.BACKGROUND)
        
        # Crear interfaz
        self.crear_interfaz()
    
    def crear_interfaz(self):
        """Crea la interfaz de login"""
        
        # Frame principal
        frame_principal = tk.Frame(self.ventana, bg=Theme.BACKGROUND)
        frame_principal.pack(fill=tk.BOTH, expand=True)
        
        # Frame de contenedor
        frame_contenedor = tk.Frame(frame_principal, bg=Theme.PANEL_BG, relief=tk.FLAT)
        frame_contenedor.pack(fill=tk.BOTH, expand=True, padx=40, pady=60)
        
        # Espaciador superior
        tk.Frame(frame_contenedor, bg=Theme.PANEL_BG, height=40).pack()
        
        # Logo/Título
        lbl_titulo = tk.Label(
            frame_contenedor,
            text="📚 Sistema Académico",
            font=Theme.font_header(),
            bg=Theme.PANEL_BG,
            fg=Theme.PRIMARY_COLOR
        )
        lbl_titulo.pack(pady=10)
        
        # Subtítulo
        lbl_subtitulo = tk.Label(
            frame_contenedor,
            text="Gestión Administrativa",
            font=Theme.font_small(),
            bg=Theme.PANEL_BG,
            fg=Theme.TEXT_LIGHT
        )
        lbl_subtitulo.pack(pady=(0, 30))
        
        # Campo Usuario
        tk.Label(
            frame_contenedor,
            text="Usuario",
            font=Theme.font_normal(),
            bg=Theme.PANEL_BG,
            fg=Theme.TEXT_COLOR
        ).pack(anchor=tk.W, padx=10, pady=(10, 5))
        
        self.entry_usuario = tk.Entry(frame_contenedor, **Theme.style_entry(), width=40)
        self.entry_usuario.pack(padx=10, pady=(0, 15), ipady=8)
        self.entry_usuario.insert(0, "admin")
        
        # Campo Contraseña
        tk.Label(
            frame_contenedor,
            text="Contraseña",
            font=Theme.font_normal(),
            bg=Theme.PANEL_BG,
            fg=Theme.TEXT_COLOR
        ).pack(anchor=tk.W, padx=10, pady=(10, 5))
        
        self.entry_contraseña = tk.Entry(
            frame_contenedor,
            show="•",
            **Theme.style_entry(),
            width=40
        )
        self.entry_contraseña.pack(padx=10, pady=(0, 5), ipady=8)
        self.entry_contraseña.insert(0, "1234")
        
        # Bind Enter para enviar
        self.entry_usuario.bind("<Return>", lambda e: self.iniciar_sesion())
        self.entry_contraseña.bind("<Return>", lambda e: self.iniciar_sesion())
        
        # Espaciador
        tk.Frame(frame_contenedor, bg=Theme.PANEL_BG, height=10).pack()
        
        # Botón Login
        btn_login = tk.Button(
            frame_contenedor,
            text="🔐 Iniciar Sesión",
            command=self.iniciar_sesion,
            **Theme.style_button_primary(),
            width=40
        )
        btn_login.pack(padx=10, pady=20, ipady=10)
        
        # Botón Limpiar
        btn_limpiar = tk.Button(
            frame_contenedor,
            text="🗑 Limpiar",
            command=self.limpiar_campos,
            **Theme.style_button_secondary(),
            width=40
        )
        btn_limpiar.pack(padx=10, pady=5, ipady=8)
        
        # Separador
        tk.Frame(frame_contenedor, bg=Theme.BORDER_COLOR, height=1).pack(fill=tk.X, pady=20, padx=10)
        
        # Información
        lbl_info = tk.Label(
            frame_contenedor,
            text="Usuario: admin | Contraseña: 1234",
            font=Theme.font_small(),
            bg=Theme.PANEL_BG,
            fg=Theme.TEXT_LIGHT
        )
        lbl_info.pack(pady=10)
        
        # Footer
        tk.Label(
            frame_contenedor,
            text="© 2024 Sistema Académico v1.0",
            font=Theme.font_small(),
            bg=Theme.PANEL_BG,
            fg=Theme.TEXT_LIGHT
        ).pack(pady=(20, 10))
    
    def limpiar_campos(self):
        """Limpia los campos de entrada"""
        self.entry_usuario.delete(0, tk.END)
        self.entry_contraseña.delete(0, tk.END)
        self.entry_usuario.insert(0, "admin")
        self.entry_contraseña.insert(0, "1234")
    
    def iniciar_sesion(self):
        """Autentica al usuario"""
        usuario = self.entry_usuario.get().strip()
        contraseña = self.entry_contraseña.get().strip()
        
        if not usuario or not contraseña:
            Utils.mostrar_advertencia("Campos requeridos", "Por favor completa todos los campos")
            return
        
        # Autenticar
        user_data = self.db.autenticar_usuario(usuario, contraseña)
        
        if user_data:
            # Generar token
            self.token = random.randint(10000, 99999)
            self.usuario_autenticado = {
                "id": user_data[0],
                "usuario": user_data[1],
                "nombre": user_data[3],
                "rol": user_data[4],
                "token": self.token,
                "hora_ingreso": Utils.obtener_fecha_hora_actual()
            }
            
            Utils.mostrar_mensaje_exito(
                "Bienvenido",
                f"Hola {self.usuario_autenticado['nombre']}\n"
                f"Token: {self.token}\n"
                f"Hora: {self.usuario_autenticado['hora_ingreso']}"
            )
            
            # Cerrar ventana de login
            self.ventana.destroy()
            
            # Llamar callback
            if self.callback:
                self.callback(self.usuario_autenticado)
        else:
            Utils.mostrar_error("Error", "Usuario o contraseña incorrectos")
            self.entry_contraseña.delete(0, tk.END)
    
    def mostrar(self):
        """Muestra la ventana de login"""
        self.ventana.mainloop()
        return self.usuario_autenticado
