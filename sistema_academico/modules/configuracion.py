"""Módulo de Configuración del Sistema"""
import tkinter as tk
from tkinter import ttk
from modules.styles import Theme
from modules.utils import Utils

class ConfiguracionModule:
    def __init__(self, parent, db):
        self.db = db
        self.frame = tk.Frame(parent, bg=Theme.BACKGROUND)
        self.crear_interfaz()
    
    def crear_interfaz(self):
        """Crea la interfaz de configuración"""
        
        frame_titulo = tk.Frame(self.frame, bg=Theme.PANEL_BG, relief=tk.FLAT)
        frame_titulo.pack(fill=tk.X, padx=20, pady=15)
        
        tk.Label(
            frame_titulo, text="⚙️ Configuración del Sistema",
            font=Theme.font_header(), bg=Theme.PANEL_BG, fg=Theme.PRIMARY_COLOR
        ).pack(anchor=tk.W)
        
        # Frame de configuración
        frame_config = tk.Frame(self.frame, bg=Theme.PANEL_BG, relief=tk.FLAT)
        frame_config.pack(fill=tk.X, padx=20, pady=15)
        
        # Sección Apariencia
        tk.Label(
            frame_config, text="🎨 Apariencia",
            font=Theme.font_subtitle(), bg=Theme.PANEL_BG, fg=Theme.TEXT_COLOR
        ).pack(anchor=tk.W, pady=(10, 10))
        
        var_tema = tk.StringVar(value="claro")
        
        tk.Radiobutton(
            frame_config, text="🌞 Modo Claro",
            variable=var_tema, value="claro",
            bg=Theme.PANEL_BG, fg=Theme.TEXT_COLOR,
            activebackground=Theme.BACKGROUND,
            activeforeground=Theme.TEXT_COLOR
        ).pack(anchor=tk.W, padx=20)
        
        tk.Radiobutton(
            frame_config, text="🌙 Modo Oscuro",
            variable=var_tema, value="oscuro",
            bg=Theme.PANEL_BG, fg=Theme.TEXT_COLOR,
            activebackground=Theme.BACKGROUND,
            activeforeground=Theme.TEXT_COLOR
        ).pack(anchor=tk.W, padx=20)
        
        # Separador
        tk.Frame(frame_config, bg=Theme.BORDER_COLOR, height=1).pack(fill=tk.X, pady=15)
        
        # Sección General
        tk.Label(
            frame_config, text="⚙️ General",
            font=Theme.font_subtitle(), bg=Theme.PANEL_BG, fg=Theme.TEXT_COLOR
        ).pack(anchor=tk.W, pady=(10, 10))
        
        frame_opciones = tk.Frame(frame_config, bg=Theme.PANEL_BG)
        frame_opciones.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(frame_opciones, text="Idioma:", font=Theme.font_normal(), bg=Theme.PANEL_BG).pack(anchor=tk.W)
        self.combo_idioma = ttk.Combobox(
            frame_opciones, values=["Español", "English", "Português"],
            state="readonly", width=30
        )
        self.combo_idioma.set("Español")
        self.combo_idioma.pack(anchor=tk.W, pady=(5, 15))
        
        frame_notif = tk.Frame(frame_config, bg=Theme.PANEL_BG)
        frame_notif.pack(fill=tk.X, padx=20, pady=10)
        
        self.var_notificaciones = tk.BooleanVar(value=True)
        tk.Checkbutton(
            frame_notif, text="Habilitar notificaciones",
            variable=self.var_notificaciones,
            bg=Theme.PANEL_BG, fg=Theme.TEXT_COLOR,
            activebackground=Theme.BACKGROUND,
            activeforeground=Theme.TEXT_COLOR,
            selectcolor=Theme.PRIMARY_COLOR
        ).pack(anchor=tk.W)
        
        # Separador
        tk.Frame(frame_config, bg=Theme.BORDER_COLOR, height=1).pack(fill=tk.X, pady=15)
        
        # Sección Base de Datos
        tk.Label(
            frame_config, text="💾 Base de Datos",
            font=Theme.font_subtitle(), bg=Theme.PANEL_BG, fg=Theme.TEXT_COLOR
        ).pack(anchor=tk.W, pady=(10, 10))
        
        frame_bd = tk.Frame(frame_config, bg=Theme.PANEL_BG)
        frame_bd.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Button(
            frame_bd, text="🔄 Respaldar Base de Datos",
            **Theme.style_button_primary()
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            frame_bd, text="♻️ Restaurar",
            **Theme.style_button_secondary()
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            frame_bd, text="🗑️ Limpiar Datos",
            **Theme.style_button_danger()
        ).pack(side=tk.LEFT, padx=5)
        
        # Botones principales
        frame_botones = tk.Frame(self.frame, bg=Theme.BACKGROUND)
        frame_botones.pack(fill=tk.X, padx=20, pady=20)
        
        tk.Button(
            frame_botones, text="💾 Guardar Cambios",
            command=self.guardar_configuracion,
            **Theme.style_button_success()
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            frame_botones, text="🔄 Restaurar Valores Predeterminados",
            command=self.restaurar_valores,
            **Theme.style_button_secondary()
        ).pack(side=tk.LEFT, padx=5)
    
    def guardar_configuracion(self):
        """Guarda la configuración"""
        Utils.mostrar_mensaje_exito("Configuración", "Cambios guardados exitosamente")
    
    def restaurar_valores(self):
        """Restaura los valores predeterminados"""
        if Utils.confirmar_accion("Restaurar", "¿Deseas restaurar los valores predeterminados?"):
            Utils.mostrar_mensaje_exito("Restaurado", "Configuración restaurada")
