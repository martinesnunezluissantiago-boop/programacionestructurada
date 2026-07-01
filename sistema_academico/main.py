"""
Módulo Principal
Interfaz principal de la aplicación
"""
import tkinter as tk
from tkinter import ttk
import threading
from datetime import datetime
from modules.styles import Theme, SYSTEM_INFO
from modules.database import DatabaseManager
from modules.utils import Utils
from modules.login import LoginWindow
from modules.dashboard import DashboardModule
from modules.estudiantes import EstudiantesModule
from modules.docentes import DocentesModule
from modules.cursos import CursosModule
from modules.matriculas import MatriculasModule
from modules.notas import NotasModule
from modules.reportes import ReportesModule
from modules.documentos import DocumentosModule
from modules.configuracion import ConfiguracionModule

class SistemaAcademico:
    """Aplicación principal del Sistema Académico"""
    
    def __init__(self):
        self.ventana_principal = None
        self.usuario_actual = None
        self.db = DatabaseManager()
        self.modo_oscuro = False
        self.modules = {}
        self.frame_contenido = None
        self.frame_actual = None
    
    def crear_interfaz_principal(self):
        """Crea la interfaz principal después del login"""
        
        self.ventana_principal = tk.Tk()
        self.ventana_principal.title(f"{SYSTEM_INFO['nombre']} - {self.usuario_actual['usuario']}")
        self.ventana_principal.geometry("1400x800")
        
        # Centrar ventana
        Utils.centrar_ventana(self.ventana_principal, 1400, 800)
        
        self.ventana_principal.configure(bg=Theme.BACKGROUND)
        
        # Crear estructura principal
        self.crear_barra_superior()
        self.crear_estructura_principal()
        self.crear_menu_archivo()
        
        # Iniciar actualización de reloj
        self.actualizar_reloj()
        
        # Cargar módulos
        self.cargar_modulos()
        
        # Mostrar dashboard inicialmente
        self.cambiar_panel("Inicio")
    
    def crear_barra_superior(self):
        """Crea la barra superior profesional"""
        
        frame_superior = tk.Frame(self.ventana_principal, bg=Theme.PRIMARY_COLOR, height=70)
        frame_superior.pack(side=tk.TOP, fill=tk.X)
        frame_superior.pack_propagate(False)
        
        # Lado izquierdo: Logo y nombre del sistema
        frame_izq = tk.Frame(frame_superior, bg=Theme.PRIMARY_COLOR)
        frame_izq.pack(side=tk.LEFT, padx=15, pady=12)
        
        lbl_logo = tk.Label(
            frame_izq,
            text="📚",
            font=("Segoe UI", 28),
            bg=Theme.PRIMARY_COLOR,
            fg="white"
        )
        lbl_logo.pack(side=tk.LEFT, padx=(0, 10))
        
        lbl_nombre_sistema = tk.Label(
            frame_izq,
            text=SYSTEM_INFO['nombre'],
            font=Theme.font_header(),
            bg=Theme.PRIMARY_COLOR,
            fg="white"
        )
        lbl_nombre_sistema.pack(side=tk.LEFT)
        
        # Lado derecho: Información del usuario y hora
        frame_der = tk.Frame(frame_superior, bg=Theme.PRIMARY_COLOR)
        frame_der.pack(side=tk.RIGHT, padx=15, pady=12)
        
        # Hora actual
        self.lbl_hora = tk.Label(
            frame_der,
            text="00:00:00",
            font=Theme.font_subtitle(),
            bg=Theme.PRIMARY_COLOR,
            fg="white"
        )
        self.lbl_hora.pack(side=tk.LEFT, padx=(0, 20))
        
        # Usuario actual
        lbl_usuario = tk.Label(
            frame_der,
            text=f"👤 {self.usuario_actual['nombre']}",
            font=Theme.font_normal(),
            bg=Theme.PRIMARY_COLOR,
            fg="white"
        )
        lbl_usuario.pack(side=tk.LEFT, padx=10)
        
        # Botón cerrar sesión
        btn_cerrar = tk.Button(
            frame_der,
            text="🚪 Cerrar Sesión",
            command=self.cerrar_sesion,
            bg=Theme.ERROR_COLOR,
            fg="white",
            font=Theme.font_button(),
            bd=0,
            cursor="hand2",
            padx=10,
            pady=5
        )
        btn_cerrar.pack(side=tk.LEFT, padx=10)
    
    def crear_estructura_principal(self):
        """Crea la estructura principal: sidebar y contenido"""
        
        frame_principal = tk.Frame(self.ventana_principal, bg=Theme.BACKGROUND)
        frame_principal.pack(fill=tk.BOTH, expand=True)
        
        # ============ SIDEBAR ============
        self.frame_sidebar = tk.Frame(
            frame_principal,
            bg=Theme.SIDEBAR_BG,
            width=250
        )
        self.frame_sidebar.pack(side=tk.LEFT, fill=tk.Y)
        self.frame_sidebar.pack_propagate(False)
        
        # Frame scrollable del sidebar
        canvas_sidebar = tk.Canvas(
            self.frame_sidebar,
            bg=Theme.SIDEBAR_BG,
            highlightthickness=0,
            bd=0
        )
        scrollbar = ttk.Scrollbar(self.frame_sidebar, orient="vertical", command=canvas_sidebar.yview)
        scrollable_frame = tk.Frame(canvas_sidebar, bg=Theme.SIDEBAR_BG)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas_sidebar.configure(scrollregion=canvas_sidebar.bbox("all"))
        )
        
        canvas_sidebar.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas_sidebar.configure(yscrollcommand=scrollbar.set)
        
        canvas_sidebar.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Título del menú
        tk.Label(
            scrollable_frame,
            text="MENÚ PRINCIPAL",
            font=Theme.font_subtitle(),
            bg=Theme.SIDEBAR_BG,
            fg=Theme.TEXT_COLOR
        ).pack(fill=tk.X, padx=15, pady=15)
        
        # Items del menú
        menu_items = [
            ("🏠 Inicio", "Inicio"),
            ("👨 Estudiantes", "Estudiantes"),
            ("👨‍🏫 Docentes", "Docentes"),
            ("📚 Cursos", "Cursos"),
            ("📝 Matrículas", "Matriculas"),
            ("📊 Notas", "Notas"),
            ("📊 Reportes", "Reportes"),
            ("📂 Documentos", "Documentos"),
            ("⚙️ Configuración", "Configuracion"),
            ("❓ Ayuda", "Ayuda"),
        ]
        
        self.botones_menu = {}
        
        for label, comando in menu_items:
            btn = tk.Button(
                scrollable_frame,
                text=label,
                font=Theme.font_normal(),
                bg=Theme.SIDEBAR_BG,
                fg=Theme.TEXT_COLOR,
                bd=0,
                anchor="w",
                padx=20,
                pady=12,
                cursor="hand2",
                command=lambda c=comando: self.cambiar_panel(c),
                activebackground=Theme.PRIMARY_COLOR,
                activeforeground="white"
            )
            btn.pack(fill=tk.X, pady=3)
            self.botones_menu[comando] = btn
        
        # Separador
        tk.Frame(scrollable_frame, bg=Theme.BORDER_COLOR, height=1).pack(fill=tk.X, pady=10)
        
        # Botón cerrar sesión en sidebar
        btn_salir = tk.Button(
            scrollable_frame,
            text="🚪 Cerrar Sesión",
            font=Theme.font_normal(),
            bg=Theme.ERROR_COLOR,
            fg="white",
            bd=0,
            anchor="w",
            padx=20,
            pady=12,
            cursor="hand2",
            command=self.cerrar_sesion
        )
        btn_salir.pack(fill=tk.X, pady=3)
        
        # ============ ÁREA DE CONTENIDO ============
        self.frame_contenido = tk.Frame(frame_principal, bg=Theme.BACKGROUND)
        self.frame_contenido.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # ============ BARRA INFERIOR ============
        self.crear_barra_inferior()
    
    def crear_barra_inferior(self):
        """Crea la barra inferior de estado"""
        
        frame_inferior = tk.Frame(self.ventana_principal, bg=Theme.PRIMARY_DARK, height=30)
        frame_inferior.pack(side=tk.BOTTOM, fill=tk.X)
        frame_inferior.pack_propagate(False)
        
        # Estado del sistema
        lbl_estado = tk.Label(
            frame_inferior,
            text="✓ Sistema operativo",
            font=Theme.font_small(),
            bg=Theme.PRIMARY_DARK,
            fg="white"
        )
        lbl_estado.pack(side=tk.LEFT, padx=15)
        
        # Usuario conectado
        lbl_usuario_estado = tk.Label(
            frame_inferior,
            text=f"Usuario: {self.usuario_actual['usuario']}",
            font=Theme.font_small(),
            bg=Theme.PRIMARY_DARK,
            fg="white"
        )
        lbl_usuario_estado.pack(side=tk.LEFT, padx=20)
        
        # Fecha
        lbl_fecha = tk.Label(
            frame_inferior,
            text=f"Fecha: {Utils.obtener_fecha_actual()}",
            font=Theme.font_small(),
            bg=Theme.PRIMARY_DARK,
            fg="white"
        )
        lbl_fecha.pack(side=tk.LEFT, padx=20)
        
        # Versión
        lbl_version = tk.Label(
            frame_inferior,
            text=f"v{SYSTEM_INFO['version']}",
            font=Theme.font_small(),
            bg=Theme.PRIMARY_DARK,
            fg="white"
        )
        lbl_version.pack(side=tk.RIGHT, padx=15)
    
    def crear_menu_archivo(self):
        """Crea el menú superior Archivo"""
        
        menu_bar = tk.Menu(self.ventana_principal)
        self.ventana_principal.config(menu=menu_bar)
        
        # Menú Archivo
        menu_archivo = tk.Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="Archivo", menu=menu_archivo)
        
        menu_archivo.add_command(label="Nuevo", command=lambda: Utils.mostrar_mensaje_exito("Nuevo", "Crear nuevo documento"))
        menu_archivo.add_command(label="Abrir", command=Utils.abrir_archivo)
        menu_archivo.add_command(label="Guardar", command=lambda: Utils.mostrar_mensaje_exito("Guardar", "Documento guardado"))
        menu_archivo.add_command(label="Guardar como...", command=lambda: Utils.guardar_archivo())
        menu_archivo.add_separator()
        menu_archivo.add_command(label="Exportar PDF", command=lambda: Utils.mostrar_mensaje_exito("Exportar", "Archivo exportado a PDF"))
        menu_archivo.add_command(label="Imprimir", command=lambda: Utils.mostrar_mensaje_exito("Imprimir", "Enviado a imprimir"))
        menu_archivo.add_separator()
        menu_archivo.add_command(label="Salir", command=self.cerrar_sesion)
        
        # Menú Ayuda
        menu_ayuda = tk.Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="Ayuda", menu=menu_ayuda)
        
        menu_ayuda.add_command(label="Acerca de...", command=self.mostrar_acerca_de)
        menu_ayuda.add_command(label="Documentación", command=lambda: Utils.mostrar_mensaje_exito("Ayuda", "Documentación en desarrollo"))
    
    def cargar_modulos(self):
        """Carga todos los módulos de la aplicación"""
        
        self.modules['Inicio'] = DashboardModule(self.frame_contenido, self.db)
        self.modules['Estudiantes'] = EstudiantesModule(self.frame_contenido, self.db)
        self.modules['Docentes'] = DocentesModule(self.frame_contenido, self.db)
        self.modules['Cursos'] = CursosModule(self.frame_contenido, self.db)
        self.modules['Matriculas'] = MatriculasModule(self.frame_contenido, self.db)
        self.modules['Notas'] = NotasModule(self.frame_contenido, self.db)
        self.modules['Reportes'] = ReportesModule(self.frame_contenido, self.db)
        self.modules['Documentos'] = DocumentosModule(self.frame_contenido, self.db, self.usuario_actual)
        self.modules['Configuracion'] = ConfiguracionModule(self.frame_contenido, self.db)
    
    def cambiar_panel(self, nombre_panel):
        """Cambia al panel indicado"""
        
        # Ocultar panel actual
        if self.frame_actual:
            self.frame_actual.pack_forget()
        
        # Mostrar nuevo panel
        if nombre_panel in self.modules:
            self.frame_actual = self.modules[nombre_panel].frame
            self.frame_actual.pack(fill=tk.BOTH, expand=True)
            
            # Actualizar botón activo
            for btn_nombre, btn in self.botones_menu.items():
                if btn_nombre == nombre_panel:
                    btn.config(bg=Theme.PRIMARY_COLOR, fg="white")
                else:
                    btn.config(bg=Theme.SIDEBAR_BG, fg=Theme.TEXT_COLOR)
            
            # Refrescar datos si el módulo lo requiere
            if hasattr(self.modules[nombre_panel], 'refrescar'):
                self.modules[nombre_panel].refrescar()
    
    def actualizar_reloj(self):
        """Actualiza la hora en la barra superior"""
        
        if self.lbl_hora:
            self.lbl_hora.config(text=Utils.obtener_hora_actual())
        
        # Programar siguiente actualización
        self.ventana_principal.after(1000, self.actualizar_reloj)
    
    def mostrar_acerca_de(self):
        """Muestra ventana Acerca de"""
        
        ventana_acerca = tk.Toplevel(self.ventana_principal)
        ventana_acerca.title("Acerca de")
        ventana_acerca.geometry("400x300")
        Utils.centrar_ventana(ventana_acerca, 400, 300)
        ventana_acerca.resizable(False, False)
        
        frame = tk.Frame(ventana_acerca, bg=Theme.PANEL_BG)
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        titulo = tk.Label(
            frame,
            text=SYSTEM_INFO['nombre'],
            font=Theme.font_header(),
            bg=Theme.PANEL_BG,
            fg=Theme.PRIMARY_COLOR
        )
        titulo.pack(pady=10)
        
        info_text = f"""
Versión: {SYSTEM_INFO['version']}
Autor: {SYSTEM_INFO['autor']}
Institución: {SYSTEM_INFO['institucion']}

Tecnologías:
• Lenguaje: {SYSTEM_INFO['lenguaje']}
• Framework: {SYSTEM_INFO['framework']}
• Base de datos: {SYSTEM_INFO['base_datos']}

© 2024 Todos los derechos reservados
        """
        
        lbl_info = tk.Label(
            frame,
            text=info_text,
            font=Theme.font_normal(),
            bg=Theme.PANEL_BG,
            fg=Theme.TEXT_COLOR,
            justify=tk.LEFT
        )
        lbl_info.pack(expand=True)
        
        btn_cerrar = tk.Button(
            frame,
            text="Cerrar",
            command=ventana_acerca.destroy,
            **Theme.style_button_primary()
        )
        btn_cerrar.pack(pady=10)
    
    def cerrar_sesion(self):
        """Cierra la sesión actual"""
        
        if Utils.confirmar_accion("Confirmación", "¿Deseas cerrar sesión?"):
            if self.ventana_principal:
                self.ventana_principal.destroy()


def main():
    """Función principal"""
    
    # Mostrar login
    login_window = LoginWindow()
    usuario = login_window.mostrar()
    
    if usuario:
        # Crear aplicación principal
        app = SistemaAcademico()
        app.usuario_actual = usuario
        app.crear_interfaz_principal()
        app.ventana_principal.mainloop()


if __name__ == "__main__":
    main()
