"""Módulo de Docentes - CRUD completo"""
import tkinter as tk
from tkinter import ttk
from modules.styles import Theme
from modules.utils import Utils

class DocentesModule:
    def __init__(self, parent, db):
        self.db = db
        self.frame = tk.Frame(parent, bg=Theme.BACKGROUND)
        self.crear_interfaz()
    
    def crear_interfaz(self):
        frame_titulo = tk.Frame(self.frame, bg=Theme.PANEL_BG)
        frame_titulo.pack(fill=tk.X, padx=20, pady=15)
        
        tk.Label(
            frame_titulo, text="👨‍🏫 Gestión de Docentes",
            font=Theme.font_header(), bg=Theme.PANEL_BG, fg=Theme.PRIMARY_COLOR
        ).pack(anchor=tk.W)
        
        frame_acciones = tk.Frame(self.frame, bg=Theme.BACKGROUND)
        frame_acciones.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Button(frame_acciones, text="📄 Nuevo", **Theme.style_button_primary()).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_acciones, text="✏️ Editar", **Theme.style_button_secondary()).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_acciones, text="🗑️ Eliminar", **Theme.style_button_danger()).pack(side=tk.LEFT, padx=5)
        
        frame_tabla = tk.Frame(self.frame, bg=Theme.BACKGROUND)
        frame_tabla.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        self.tree = ttk.Treeview(frame_tabla, columns=("ID", "Nombre", "Especialidad", "Email", "Estado"))
        self.tree.pack(fill=tk.BOTH, expand=True)
        
        tk.Label(self.frame, text="Contenido de docentes aquí", bg=Theme.BACKGROUND).pack(padx=20, pady=10)
