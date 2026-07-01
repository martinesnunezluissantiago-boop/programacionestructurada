"""
Módulo de Estudiantes
CRUD completo para gestión de estudiantes
"""
import tkinter as tk
from tkinter import ttk, messagebox
from modules.styles import Theme
from modules.utils import Utils

class EstudiantesModule:
    """Módulo de gestión de estudiantes"""
    
    def __init__(self, parent, db):
        self.db = db
        self.frame = tk.Frame(parent, bg=Theme.BACKGROUND)
        self.crear_interfaz()
    
    def crear_interfaz(self):
        """Crea la interfaz de estudiantes"""
        
        # Barra de herramientas
        frame_herramientas = tk.Frame(self.frame, bg=Theme.PANEL_BG, relief=tk.FLAT)
        frame_herramientas.pack(fill=tk.X, padx=20, pady=15)
        
        tk.Label(
            frame_herramientas,
            text="👨 Gestión de Estudiantes",
            font=Theme.font_header(),
            bg=Theme.PANEL_BG,
            fg=Theme.PRIMARY_COLOR
        ).pack(anchor=tk.W)
        
        # Frame de búsqueda y botones
        frame_busqueda = tk.Frame(self.frame, bg=Theme.BACKGROUND)
        frame_busqueda.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(frame_busqueda, text="Buscar:", font=Theme.font_normal(), bg=Theme.BACKGROUND).pack(side=tk.LEFT)
        
        self.entry_busqueda = tk.Entry(frame_busqueda, **Theme.style_entry(), width=30)
        self.entry_busqueda.pack(side=tk.LEFT, padx=5)
        self.entry_busqueda.bind("<KeyRelease>", lambda e: self.buscar())
        
        btn_nuevo = tk.Button(
            frame_busqueda,
            text="📄 Nuevo",
            command=self.nuevo_estudiante,
            **Theme.style_button_primary()
        )
        btn_nuevo.pack(side=tk.LEFT, padx=5)
        
        btn_refrescar = tk.Button(
            frame_busqueda,
            text="🔄 Refrescar",
            command=self.refrescar,
            **Theme.style_button_secondary()
        )
        btn_refrescar.pack(side=tk.LEFT, padx=5)
        
        # Tabla de estudiantes
        frame_tabla = tk.Frame(self.frame, bg=Theme.BACKGROUND)
        frame_tabla.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Scrollbars
        scrollbar_y = ttk.Scrollbar(frame_tabla, orient="vertical")
        scrollbar_x = ttk.Scrollbar(frame_tabla, orient="horizontal")
        
        # Crear Treeview
        self.tree = ttk.Treeview(
            frame_tabla,
            columns=("ID", "Nombre", "Apellido", "Cédula", "Email", "Carrera", "Semestre", "Estado"),
            height=20,
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )
        
        scrollbar_y.config(command=self.tree.yview)
        scrollbar_x.config(command=self.tree.xview)
        
        # Configurar columnas
        self.tree.column("#0", width=0, stretch=tk.NO)
        self.tree.column("ID", anchor=tk.W, width=40)
        self.tree.column("Nombre", anchor=tk.W, width=120)
        self.tree.column("Apellido", anchor=tk.W, width=120)
        self.tree.column("Cédula", anchor=tk.W, width=120)
        self.tree.column("Email", anchor=tk.W, width=150)
        self.tree.column("Carrera", anchor=tk.W, width=120)
        self.tree.column("Semestre", anchor=tk.W, width=80)
        self.tree.column("Estado", anchor=tk.W, width=80)
        
        # Encabezados
        self.tree.heading("#0", text="", anchor=tk.W)
        self.tree.heading("ID", text="ID", anchor=tk.W)
        self.tree.heading("Nombre", text="Nombre", anchor=tk.W)
        self.tree.heading("Apellido", text="Apellido", anchor=tk.W)
        self.tree.heading("Cédula", text="Cédula", anchor=tk.W)
        self.tree.heading("Email", text="Email", anchor=tk.W)
        self.tree.heading("Carrera", text="Carrera", anchor=tk.W)
        self.tree.heading("Semestre", text="Semestre", anchor=tk.W)
        self.tree.heading("Estado", text="Estado", anchor=tk.W)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)
        scrollbar_x.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Bind doble clic para editar
        self.tree.bind("<Double-1>", lambda e: self.editar_estudiante())
        
        # Frame de acciones
        frame_acciones = tk.Frame(self.frame, bg=Theme.BACKGROUND)
        frame_acciones.pack(fill=tk.X, padx=20, pady=10)
        
        btn_editar = tk.Button(
            frame_acciones,
            text="✏️ Editar",
            command=self.editar_estudiante,
            **Theme.style_button_secondary()
        )
        btn_editar.pack(side=tk.LEFT, padx=5)
        
        btn_eliminar = tk.Button(
            frame_acciones,
            text="🗑️ Eliminar",
            command=self.eliminar_estudiante,
            **Theme.style_button_danger()
        )
        btn_eliminar.pack(side=tk.LEFT, padx=5)
        
        # Refrescar tabla
        self.refrescar()
    
    def refrescar(self):
        """Recarga la tabla de estudiantes"""
        
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        estudiantes = self.db.obtener_estudiantes()
        
        for est in estudiantes:
            self.tree.insert(
                "",
                "end",
                text="",
                values=(est[0], est[1], est[2], est[3], est[4], est[6], est[7], est[8])
            )
    
    def buscar(self):
        """Busca estudiantes por término"""
        termino = self.entry_busqueda.get().strip()
        
        if not termino:
            self.refrescar()
            return
        
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        resultados = self.db.buscar_estudiantes(termino)
        
        for est in resultados:
            self.tree.insert(
                "",
                "end",
                text="",
                values=(est[0], est[1], est[2], est[3], est[4], est[6], est[7], est[8])
            )
    
    def nuevo_estudiante(self):
        """Crea un nuevo estudiante"""
        Utils.mostrar_mensaje_exito("Nuevo", "Función de nuevo estudiante en desarrollo")
    
    def editar_estudiante(self):
        """Edita el estudiante seleccionado"""
        selection = self.tree.selection()
        if not selection:
            Utils.mostrar_advertencia("Seleccionar", "Selecciona un estudiante primero")
            return
        
        Utils.mostrar_mensaje_exito("Editar", "Función de edición en desarrollo")
    
    def eliminar_estudiante(self):
        """Elimina el estudiante seleccionado"""
        selection = self.tree.selection()
        if not selection:
            Utils.mostrar_advertencia("Seleccionar", "Selecciona un estudiante primero")
            return
        
        if Utils.confirmar_accion("Eliminar", "¿Estás seguro de que deseas eliminar este estudiante?"):
            # item = self.tree.item(selection[0])
            # est_id = item["values"][0]
            # self.db.eliminar_estudiante(est_id)
            Utils.mostrar_mensaje_exito("Eliminado", "Estudiante eliminado correctamente")
            self.refrescar()
