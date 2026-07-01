"""
Módulo Dashboard
Panel principal con estadísticas
"""
import tkinter as tk
from tkinter import ttk
from modules.styles import Theme
from modules.database import DatabaseManager

class DashboardModule:
    """Módulo del Dashboard principal"""
    
    def __init__(self, parent, db):
        self.db = db
        self.frame = tk.Frame(parent, bg=Theme.BACKGROUND)
        self.crear_interfaz()
    
    def crear_interfaz(self):
        """Crea la interfaz del dashboard"""
        
        # Encabezado
        frame_encabezado = tk.Frame(self.frame, bg=Theme.BACKGROUND)
        frame_encabezado.pack(fill=tk.X, padx=30, pady=20)
        
        lbl_titulo = tk.Label(
            frame_encabezado,
            text="Dashboard",
            font=Theme.font_header(),
            bg=Theme.BACKGROUND,
            fg=Theme.PRIMARY_COLOR
        )
        lbl_titulo.pack(anchor=tk.W)
        
        lbl_subtitulo = tk.Label(
            frame_encabezado,
            text="Bienvenido al Sistema Académico",
            font=Theme.font_small(),
            bg=Theme.BACKGROUND,
            fg=Theme.TEXT_LIGHT
        )
        lbl_subtitulo.pack(anchor=tk.W, pady=(5, 0))
        
        # Frame de tarjetas
        frame_tarjetas = tk.Frame(self.frame, bg=Theme.BACKGROUND)
        frame_tarjetas.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)
        
        # Configurar grid
        for i in range(2):
            frame_tarjetas.grid_columnconfigure(i, weight=1)
        
        # Tarjetas de estadísticas
        self.tarjetas = {}
        
        tarjetas_config = [
            ("👨 Estudiantes", "estudiantes", "#3B82F6"),
            ("👨‍🏫 Docentes", "docentes", "#8B5CF6"),
            ("📚 Cursos", "cursos", "#EC4899"),
            ("📝 Matrículas", "matriculas", "#F59E0B"),
            ("📂 Documentos", "documentos", "#10B981"),
            ("📊 Reportes", "reportes", "#06B6D4"),
        ]
        
        for idx, (titulo, clave, color) in enumerate(tarjetas_config):
            fila = idx // 2
            columna = idx % 2
            
            tarjeta = self.crear_tarjeta(
                frame_tarjetas,
                titulo,
                clave,
                color
            )
            tarjeta.grid(row=fila, column=columna, padx=10, pady=10, sticky="nsew")
            frame_tarjetas.grid_rowconfigure(fila, weight=1)
            self.tarjetas[clave] = tarjeta
        
        # Refrescar datos
        self.refrescar()
    
    def crear_tarjeta(self, parent, titulo, clave, color):
        """Crea una tarjeta de estadística"""
        
        frame_tarjeta = tk.Frame(
            parent,
            bg=Theme.PANEL_BG,
            relief=tk.FLAT,
            borderwidth=1,
            highlightthickness=0
        )
        frame_tarjeta.pack_propagate(False)
        
        # Borde superior de color
        frame_borde = tk.Frame(frame_tarjeta, bg=color, height=5)
        frame_borde.pack(fill=tk.X)
        
        # Contenido
        frame_contenido = tk.Frame(frame_tarjeta, bg=Theme.PANEL_BG)
        frame_contenido.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        lbl_titulo = tk.Label(
            frame_contenido,
            text=titulo,
            font=Theme.font_subtitle(),
            bg=Theme.PANEL_BG,
            fg=Theme.TEXT_COLOR
        )
        lbl_titulo.pack(anchor=tk.W)
        
        # Número (dinámico)
        self.lbl_numero = tk.Label(
            frame_contenido,
            text="0",
            font=("Segoe UI", 32, "bold"),
            bg=Theme.PANEL_BG,
            fg=color
        )
        self.lbl_numero.pack(anchor=tk.W, pady=(10, 0))
        
        # Guardar referencia al label del número para actualizar después
        if not hasattr(self, 'labels_numeros'):
            self.labels_numeros = {}
        self.labels_numeros[clave] = self.lbl_numero
        
        return frame_tarjeta
    
    def refrescar(self):
        """Actualiza las estadísticas"""
        
        stats = self.db.obtener_estadisticas()
        
        # Mapeo de estadísticas
        mapeo = {
            'estudiantes': 'estudiantes',
            'docentes': 'docentes',
            'cursos': 'cursos',
            'matriculas': 'matriculas',
            'documentos': 'documentos',
            'reportes': 'reportes'  # Este puede ser un cálculo
        }
        
        # Aquí habría que hacer que cada label de tarjeta se actualice
        # Por ahora dejamos la estructura lista
