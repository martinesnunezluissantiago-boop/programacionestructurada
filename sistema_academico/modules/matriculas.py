"""Módulo de Matrículas"""
import tkinter as tk
from tkinter import ttk
from modules.styles import Theme

class MatriculasModule:
    def __init__(self, parent, db):
        self.db = db
        self.frame = tk.Frame(parent, bg=Theme.BACKGROUND)
        self.crear_interfaz()
    
    def crear_interfaz(self):
        frame_titulo = tk.Frame(self.frame, bg=Theme.PANEL_BG)
        frame_titulo.pack(fill=tk.X, padx=20, pady=15)
        
        tk.Label(
            frame_titulo, text="📝 Gestión de Matrículas",
            font=Theme.font_header(), bg=Theme.PANEL_BG, fg=Theme.PRIMARY_COLOR
        ).pack(anchor=tk.W)
        
        frame_acciones = tk.Frame(self.frame, bg=Theme.BACKGROUND)
        frame_acciones.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Button(frame_acciones, text="📄 Nueva Matrícula", **Theme.style_button_primary()).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_acciones, text="✏️ Editar", **Theme.style_button_secondary()).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_acciones, text="🗑️ Eliminar", **Theme.style_button_danger()).pack(side=tk.LEFT, padx=5)
        
        tk.Label(self.frame, text="Contenido de matrículas aquí", bg=Theme.BACKGROUND).pack(padx=20, pady=10)
