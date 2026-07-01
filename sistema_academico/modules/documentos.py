"""Módulo de Documentos Académicos"""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from modules.styles import Theme
from modules.utils import Utils
from datetime import datetime

class DocumentosModule:
    def __init__(self, parent, db, usuario):
        self.db = db
        self.usuario = usuario
        self.frame = tk.Frame(parent, bg=Theme.BACKGROUND)
        self.crear_interfaz()
    
    def crear_interfaz(self):
        """Crea la interfaz del editor de documentos"""
        
        # Barra superior
        frame_titulo = tk.Frame(self.frame, bg=Theme.PANEL_BG, relief=tk.FLAT)
        frame_titulo.pack(fill=tk.X, padx=20, pady=15)
        
        tk.Label(
            frame_titulo, text="📂 Documentos Académicos",
            font=Theme.font_header(), bg=Theme.PANEL_BG, fg=Theme.PRIMARY_COLOR
        ).pack(anchor=tk.W, side=tk.LEFT)
        
        # Frame de opciones
        frame_opciones = tk.Frame(self.frame, bg=Theme.BACKGROUND)
        frame_opciones.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(frame_opciones, text="Ver:", font=Theme.font_normal(), bg=Theme.BACKGROUND).pack(side=tk.LEFT)
        self.var_vista = tk.StringVar(value="editor")
        tk.Radiobutton(
            frame_opciones, text="Editor", variable=self.var_vista, value="editor",
            bg=Theme.BACKGROUND, fg=Theme.TEXT_COLOR,
            command=self.cambiar_vista
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Radiobutton(
            frame_opciones, text="Mis Documentos", variable=self.var_vista, value="lista",
            bg=Theme.BACKGROUND, fg=Theme.TEXT_COLOR,
            command=self.cambiar_vista
        ).pack(side=tk.LEFT, padx=5)
        
        # Frame contenedor
        self.frame_editor = tk.Frame(self.frame, bg=Theme.BACKGROUND)
        self.frame_editor.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        self.frame_lista = tk.Frame(self.frame, bg=Theme.BACKGROUND)
        
        self.crear_editor()
        self.crear_lista()
        
        # Mostrar editor por defecto
        self.cambiar_vista()
    
    def crear_editor(self):
        """Crea el editor de documentos"""
        
        # Datos del documento
        frame_datos = tk.Frame(self.frame_editor, bg=Theme.PANEL_BG, relief=tk.FLAT)
        frame_datos.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(frame_datos, text="Título:", font=Theme.font_normal(), bg=Theme.PANEL_BG).pack(anchor=tk.W, padx=10, pady=(10, 0))
        self.entry_titulo = tk.Entry(frame_datos, **Theme.style_entry(), width=80)
        self.entry_titulo.pack(anchor=tk.W, padx=10, pady=(5, 10), ipady=5)
        
        frame_filas = tk.Frame(frame_datos, bg=Theme.PANEL_BG)
        frame_filas.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        # Materia
        tk.Label(frame_filas, text="Materia:", font=Theme.font_normal(), bg=Theme.PANEL_BG).pack(side=tk.LEFT)
        self.entry_materia = tk.Entry(frame_filas, **Theme.style_entry(), width=30)
        self.entry_materia.pack(side=tk.LEFT, padx=10)
        
        # Autor
        tk.Label(frame_filas, text="Autor:", font=Theme.font_normal(), bg=Theme.PANEL_BG).pack(side=tk.LEFT, padx=(20, 0))
        self.entry_autor = tk.Entry(frame_filas, **Theme.style_entry(), width=30)
        self.entry_autor.pack(side=tk.LEFT, padx=10)
        self.entry_autor.insert(0, self.usuario['nombre'])
        
        # Editor de contenido
        frame_editor_content = tk.Frame(self.frame_editor, bg=Theme.PANEL_BG)
        frame_editor_content.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        from tkinter.scrolledtext import ScrolledText
        self.text_contenido = ScrolledText(
            frame_editor_content,
            font=("Segoe UI", 10),
            bg=Theme.PANEL_BG,
            fg=Theme.TEXT_COLOR,
            insertbackground=Theme.PRIMARY_COLOR,
            wrap=tk.WORD,
            relief=tk.FLAT,
            borderwidth=1
        )
        self.text_contenido.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Barra de estado
        frame_estado = tk.Frame(self.frame_editor, bg=Theme.BORDER_COLOR, height=1)
        frame_estado.pack(fill=tk.X)
        
        frame_info = tk.Frame(self.frame_editor, bg=Theme.PANEL_BG)
        frame_info.pack(fill=tk.X, padx=10, pady=10)
        
        self.lbl_caracteres = tk.Label(
            frame_info, text="Caracteres: 0",
            font=Theme.font_small(), bg=Theme.PANEL_BG, fg=Theme.TEXT_LIGHT
        )
        self.lbl_caracteres.pack(side=tk.LEFT, padx=10)
        
        self.lbl_palabras = tk.Label(
            frame_info, text="Palabras: 0",
            font=Theme.font_small(), bg=Theme.PANEL_BG, fg=Theme.TEXT_LIGHT
        )
        self.lbl_palabras.pack(side=tk.LEFT, padx=10)
        
        self.text_contenido.bind("<KeyRelease>", self.actualizar_contadores)
        
        # Botones de acción
        frame_botones = tk.Frame(self.frame_editor, bg=Theme.BACKGROUND)
        frame_botones.pack(fill=tk.X, pady=10)
        
        tk.Button(
            frame_botones, text="💾 Guardar", command=self.guardar_documento,
            **Theme.style_button_success()
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            frame_botones, text="📄 Nuevo", command=self.nuevo_documento,
            **Theme.style_button_primary()
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            frame_botones, text="🗑️ Limpiar", command=self.limpiar_formulario,
            **Theme.style_button_secondary()
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            frame_botones, text="📤 Exportar PDF", command=self.exportar_pdf,
            **Theme.style_button_primary()
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            frame_botones, text="🖨️ Imprimir", command=self.imprimir,
            **Theme.style_button_secondary()
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            frame_botones, text="📂 Abrir", command=self.abrir_archivo,
            **Theme.style_button_secondary()
        ).pack(side=tk.LEFT, padx=5)
    
    def crear_lista(self):
        """Crea la lista de documentos"""
        
        frame_tabla = tk.Frame(self.frame_lista, bg=Theme.BACKGROUND)
        frame_tabla.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        self.tree_docs = ttk.Treeview(
            frame_tabla,
            columns=("ID", "Título", "Materia", "Autor", "Fecha"),
            height=15
        )
        self.tree_docs.pack(fill=tk.BOTH, expand=True)
        
        self.tree_docs.column("#0", width=0)
        self.tree_docs.column("ID", width=40)
        self.tree_docs.column("Título", width=200)
        self.tree_docs.column("Materia", width=150)
        self.tree_docs.column("Autor", width=150)
        self.tree_docs.column("Fecha", width=150)
        
        self.tree_docs.heading("ID", text="ID")
        self.tree_docs.heading("Título", text="Título")
        self.tree_docs.heading("Materia", text="Materia")
        self.tree_docs.heading("Autor", text="Autor")
        self.tree_docs.heading("Fecha", text="Fecha")
        
        self.actualizar_lista_documentos()
    
    def cambiar_vista(self):
        """Cambia entre vista de editor y lista"""
        if self.var_vista.get() == "editor":
            self.frame_lista.pack_forget()
            self.frame_editor.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        else:
            self.frame_editor.pack_forget()
            self.frame_lista.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
            self.actualizar_lista_documentos()
    
    def actualizar_contadores(self, event=None):
        """Actualiza contadores de caracteres y palabras"""
        contenido = self.text_contenido.get("1.0", tk.END)
        caracteres = Utils.contar_caracteres(contenido) - 1  # -1 por el salto final
        palabras = Utils.contar_palabras(contenido)
        
        self.lbl_caracteres.config(text=f"Caracteres: {caracteres}")
        self.lbl_palabras.config(text=f"Palabras: {palabras}")
    
    def guardar_documento(self):
        """Guarda el documento en la base de datos"""
        titulo = self.entry_titulo.get().strip()
        materia = self.entry_materia.get().strip()
        autor = self.entry_autor.get().strip()
        contenido = self.text_contenido.get("1.0", tk.END).strip()
        
        if not titulo or not contenido:
            Utils.mostrar_advertencia("Campos requeridos", "Completa título y contenido")
            return
        
        try:
            self.db.guardar_documento(titulo, materia, autor, contenido, self.usuario['id'])
            Utils.mostrar_mensaje_exito("Guardado", "Documento guardado exitosamente")
            self.limpiar_formulario()
        except Exception as e:
            Utils.mostrar_error("Error", f"Error al guardar: {e}")
    
    def nuevo_documento(self):
        """Crea un nuevo documento"""
        self.limpiar_formulario()
    
    def limpiar_formulario(self):
        """Limpia el formulario"""
        Utils.limpiar_entrada(self.entry_titulo)
        Utils.limpiar_entrada(self.entry_materia)
        Utils.limpiar_entrada(self.entry_autor)
        Utils.limpiar_text(self.text_contenido)
        self.entry_autor.insert(0, self.usuario['nombre'])
    
    def exportar_pdf(self):
        """Exporta el documento a PDF"""
        titulo = self.entry_titulo.get().strip() or "documento"
        contenido = self.text_contenido.get("1.0", tk.END).strip()
        
        if not contenido:
            Utils.mostrar_advertencia("Vacío", "El documento está vacío")
            return
        
        archivo = Utils.guardar_archivo(f"{titulo}.pdf", [("PDF", "*.pdf")])
        if archivo:
            Utils.exportar_a_pdf(titulo, contenido, archivo)
            Utils.mostrar_mensaje_exito("Exportado", "Archivo PDF creado")
    
    def imprimir(self):
        """Imprime el documento"""
        Utils.mostrar_mensaje_exito("Imprimir", "Función en desarrollo")
    
    def abrir_archivo(self):
        """Abre un archivo de texto"""
        archivo = Utils.abrir_archivo()
        if archivo:
            try:
                with open(archivo, 'r', encoding='utf-8') as f:
                    contenido = f.read()
                self.text_contenido.delete("1.0", tk.END)
                self.text_contenido.insert("1.0", contenido)
                self.entry_titulo.delete(0, tk.END)
                self.entry_titulo.insert(0, archivo.split('/')[-1])
            except Exception as e:
                Utils.mostrar_error("Error", f"No se pudo abrir: {e}")
    
    def actualizar_lista_documentos(self):
        """Actualiza la lista de documentos"""
        for item in self.tree_docs.get_children():
            self.tree_docs.delete(item)
        
        try:
            documentos = self.db.obtener_documentos(self.usuario['id'])
            for doc in documentos:
                self.tree_docs.insert(
                    "", "end", text="",
                    values=(doc[0], doc[1], doc[2], doc[3], doc[5])
                )
        except Exception as e:
            print(f"Error al cargar documentos: {e}")
