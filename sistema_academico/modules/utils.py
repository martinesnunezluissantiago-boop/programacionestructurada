"""
Módulo de Utilidades
Funciones comunes y herramientas auxiliares
"""
import tkinter as tk
from tkinter import messagebox, filedialog
from datetime import datetime
import json
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment

class Utils:
    """Clase con funciones de utilidad"""
    
    @staticmethod
    def obtener_hora_actual():
        """Retorna la hora actual formateada"""
        return datetime.now().strftime("%H:%M:%S")
    
    @staticmethod
    def obtener_fecha_actual():
        """Retorna la fecha actual formateada"""
        return datetime.now().strftime("%d/%m/%Y")
    
    @staticmethod
    def obtener_fecha_hora_actual():
        """Retorna fecha y hora actual formateadas"""
        return datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    
    @staticmethod
    def validar_email(email):
        """Valida formato de email"""
        import re
        patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(patron, email) is not None
    
    @staticmethod
    def validar_numero(valor):
        """Valida si es un número"""
        try:
            float(valor)
            return True
        except ValueError:
            return False
    
    @staticmethod
    def validar_cedula(cedula):
        """Valida formato de cédula"""
        return len(cedula) >= 5 and cedula.isalnum()
    
    @staticmethod
    def centrar_ventana(ventana, ancho, alto):
        """Centra una ventana en la pantalla"""
        pantalla_ancho = ventana.winfo_screenwidth()
        pantalla_alto = ventana.winfo_screenheight()
        
        x = (pantalla_ancho - ancho) // 2
        y = (pantalla_alto - alto) // 2
        
        ventana.geometry(f"{ancho}x{alto}+{x}+{y}")
    
    @staticmethod
    def crear_separador(parent, alto=1):
        """Crea un separador visual"""
        sep = tk.Frame(parent, height=alto, bg="#E5E7EB")
        sep.pack(fill=tk.X, pady=5)
        return sep
    
    @staticmethod
    def contar_palabras(texto):
        """Cuenta las palabras en un texto"""
        return len(texto.split())
    
    @staticmethod
    def contar_caracteres(texto):
        """Cuenta los caracteres en un texto"""
        return len(texto)
    
    @staticmethod
    def sanitizar_nombre_archivo(nombre):
        """Limpia un nombre de archivo de caracteres inválidos"""
        caracteres_invalidos = ['<', '>', ':', '"', '/', '\\', '|', '?', '*']
        for char in caracteres_invalidos:
            nombre = nombre.replace(char, '_')
        return nombre
    
    @staticmethod
    def exportar_a_pdf(titulo, contenido, nombre_archivo="documento.pdf"):
        """Exporta contenido a PDF"""
        try:
            from reportlab.pdfgen import canvas
            
            doc = SimpleDocTemplate(nombre_archivo, pagesize=letter)
            story = []
            styles = getSampleStyleSheet()
            
            # Estilos personalizados
            titulo_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=16,
                textColor=colors.HexColor('#2563EB'),
                spaceAfter=30,
                alignment=1  # Center
            )
            
            # Agregar título
            story.append(Paragraph(titulo, titulo_style))
            story.append(Spacer(1, 0.3*inch))
            
            # Agregar contenido
            for linea in contenido.split('\n'):
                if linea.strip():
                    story.append(Paragraph(linea, styles['Normal']))
            
            # Agregar pie de página
            story.append(Spacer(1, 0.5*inch))
            story.append(Paragraph(f"Generado: {Utils.obtener_fecha_hora_actual()}", styles['Normal']))
            
            doc.build(story)
            return True
        except Exception as e:
            print(f"Error al exportar PDF: {e}")
            return False
    
    @staticmethod
    def exportar_a_excel(datos, nombre_archivo="datos.xlsx", encabezados=None):
        """Exporta datos a Excel"""
        try:
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = "Datos"
            
            # Agregar encabezados
            if encabezados:
                for col, encabezado in enumerate(encabezados, start=1):
                    celda = ws.cell(row=1, column=col)
                    celda.value = encabezado
                    celda.font = Font(bold=True, color="FFFFFF")
                    celda.fill = PatternFill(start_color="#2563EB", end_color="#2563EB", fill_type="solid")
                    celda.alignment = Alignment(horizontal="center", vertical="center")
            
            # Agregar datos
            for fila_idx, fila_datos in enumerate(datos, start=2 if encabezados else 1):
                for col_idx, valor in enumerate(fila_datos, start=1):
                    ws.cell(row=fila_idx, column=col_idx).value = valor
            
            # Ajustar ancho de columnas
            for column in ws.columns:
                max_length = 0
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except:
                        pass
                ws.column_dimensions[column[0].column_letter].width = min(max_length + 2, 50)
            
            wb.save(nombre_archivo)
            return True
        except Exception as e:
            print(f"Error al exportar Excel: {e}")
            return False
    
    @staticmethod
    def limpiar_entrada(entrada_widget):
        """Limpia el contenido de un Entry widget"""
        entrada_widget.delete(0, tk.END)
    
    @staticmethod
    def limpiar_text(text_widget):
        """Limpia el contenido de un Text widget"""
        text_widget.delete("1.0", tk.END)
    
    @staticmethod
    def cargar_configuracion(archivo_config="config.json"):
        """Carga configuración desde JSON"""
        try:
            if os.path.exists(archivo_config):
                with open(archivo_config, 'r', encoding='utf-8') as f:
                    return json.load(f)
            return {}
        except Exception as e:
            print(f"Error al cargar configuración: {e}")
            return {}
    
    @staticmethod
    def guardar_configuracion(datos, archivo_config="config.json"):
        """Guarda configuración a JSON"""
        try:
            with open(archivo_config, 'w', encoding='utf-8') as f:
                json.dump(datos, f, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error al guardar configuración: {e}")
            return False
    
    @staticmethod
    def mostrar_mensaje_exito(titulo, mensaje):
        """Muestra mensaje de éxito"""
        messagebox.showinfo(titulo, mensaje)
    
    @staticmethod
    def mostrar_error(titulo, mensaje):
        """Muestra mensaje de error"""
        messagebox.showerror(titulo, mensaje)
    
    @staticmethod
    def mostrar_advertencia(titulo, mensaje):
        """Muestra mensaje de advertencia"""
        messagebox.showwarning(titulo, mensaje)
    
    @staticmethod
    def confirmar_accion(titulo, mensaje):
        """Pide confirmación del usuario"""
        return messagebox.askyesno(titulo, mensaje)
    
    @staticmethod
    def abrir_archivo():
        """Abre diálogo para seleccionar archivo"""
        return filedialog.askopenfilename()
    
    @staticmethod
    def guardar_archivo(nombre_por_defecto="", tipos_archivo=None):
        """Abre diálogo para guardar archivo"""
        if tipos_archivo is None:
            tipos_archivo = [("Todos los archivos", "*.*")]
        
        return filedialog.asksaveasfilename(
            defaultextension=".txt",
            initialfile=nombre_por_defecto,
            filetypes=tipos_archivo
        )
    
    @staticmethod
    def obtener_carpeta():
        """Abre diálogo para seleccionar carpeta"""
        return filedialog.askdirectory()


class AnimationHelper:
    """Ayuda para crear animaciones simples"""
    
    @staticmethod
    def fade_in(widget, pasos=20, delay=10):
        """Anima la aparición de un widget"""
        # Implementación simplificada
        widget.update()
    
    @staticmethod
    def fade_out(widget, pasos=20, delay=10):
        """Anima la desaparición de un widget"""
        # Implementación simplificada
        widget.update()
    
    @staticmethod
    def cambiar_panel(frame_actual, frame_nuevo):
        """Cambia entre paneles con efecto suave"""
        frame_actual.pack_forget()
        frame_nuevo.pack(fill=tk.BOTH, expand=True)
        frame_nuevo.update()


class ProgressBar:
    """Indicador de progreso personalizado"""
    
    def __init__(self, parent, max_value=100, width=200, height=20):
        self.parent = parent
        self.max_value = max_value
        self.current_value = 0
        self.width = width
        self.height = height
        
        self.canvas = tk.Canvas(
            parent,
            width=width,
            height=height,
            bg="#E5E7EB",
            bd=0,
            highlightthickness=0
        )
    
    def set_value(self, value):
        """Establece el valor de progreso"""
        self.current_value = min(value, self.max_value)
        self.dibujar()
    
    def dibujar(self):
        """Dibuja la barra de progreso"""
        self.canvas.delete("all")
        
        # Borde
        self.canvas.create_rectangle(
            0, 0, self.width, self.height,
            fill="#E5E7EB",
            outline="#9CA3AF",
            width=1
        )
        
        # Barra de progreso
        progreso = (self.current_value / self.max_value) * self.width
        self.canvas.create_rectangle(
            0, 0, progreso, self.height,
            fill="#2563EB",
            outline="",
            width=0
        )
        
        # Porcentaje
        porcentaje = int((self.current_value / self.max_value) * 100)
        self.canvas.create_text(
            self.width // 2,
            self.height // 2,
            text=f"{porcentaje}%",
            fill="#FFFFFF" if progreso > self.width // 2 else "#374151",
            font=("Segoe UI", 9, "bold")
        )
    
    def pack(self, **kwargs):
        """Empaqueta el canvas"""
        self.canvas.pack(**kwargs)
        self.dibujar()
