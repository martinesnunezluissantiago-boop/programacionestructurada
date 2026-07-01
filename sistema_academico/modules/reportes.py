"""Módulo de Reportes"""
import tkinter as tk
from tkinter import ttk
from modules.styles import Theme

class ReportesModule:
    def __init__(self, parent, db):
        self.db = db
        self.frame = tk.Frame(parent, bg=Theme.BACKGROUND)
        self.crear_interfaz()
    
    def crear_interfaz(self):
        frame_titulo = tk.Frame(self.frame, bg=Theme.PANEL_BG)
        frame_titulo.pack(fill=tk.X, padx=20, pady=15)
        
        tk.Label(
            frame_titulo, text="📊 Reportes y Análisis",
            font=Theme.font_header(), bg=Theme.PANEL_BG, fg=Theme.PRIMARY_COLOR
        ).pack(anchor=tk.W)
        
        frame_acciones = tk.Frame(self.frame, bg=Theme.BACKGROUND)
        frame_acciones.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Button(frame_acciones, text="📤 Exportar PDF", **Theme.style_button_primary()).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_acciones, text="📊 Exportar Excel", **Theme.style_button_secondary()).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_acciones, text="🖨️ Imprimir", **Theme.style_button_secondary()).pack(side=tk.LEFT, padx=5)
        
        frame_opciones = tk.Frame(self.frame, bg=Theme.BACKGROUND)
        frame_opciones.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(frame_opciones, text="Selecciona tipo de reporte:", font=Theme.font_normal(), bg=Theme.BACKGROUND).pack(anchor=tk.W)
        
        opciones = ["Estudiantes", "Docentes", "Calificaciones", "Matrículas", "Desempeño"]
        self.var_reporte = tk.StringVar(value="Estudiantes")
        
        for opcion in opciones:
            tk.Radiobutton(
                frame_opciones, text=opcion, variable=self.var_reporte, value=opcion,
                bg=Theme.BACKGROUND, fg=Theme.TEXT_COLOR
            ).pack(anchor=tk.W)
        
        tk.Label(self.frame, text="Vista previa del reporte aquí", bg=Theme.BACKGROUND).pack(padx=20, pady=10)
