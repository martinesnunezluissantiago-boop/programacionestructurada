"""
Módulo de Estilos y Temas
Define colores, fuentes y estilos de la aplicación
"""
import tkinter.font as tkFont

class Theme:
    """Gestor centralizado de estilos y temas"""
    
    # Colores principales
    PRIMARY_COLOR = "#2563EB"        # Azul principal
    PRIMARY_DARK = "#1E3A8A"         # Azul oscuro
    BACKGROUND = "#F3F4F6"           # Fondo general
    PANEL_BG = "#FFFFFF"             # Fondo de paneles
    TEXT_COLOR = "#374151"           # Color de texto
    TEXT_LIGHT = "#6B7280"           # Texto más claro
    SUCCESS_COLOR = "#22C55E"        # Verde (éxito)
    WARNING_COLOR = "#F59E0B"        # Naranja (advertencia)
    ERROR_COLOR = "#EF4444"          # Rojo (error)
    BORDER_COLOR = "#E5E7EB"         # Color de bordes
    SIDEBAR_BG = "#F8FAFC"           # Fondo del sidebar
    
    # Modo oscuro
    DARK_MODE = {
        "bg": "#1F2937",
        "text": "#F3F4F6",
        "panel": "#2D3748",
        "sidebar": "#111827",
        "border": "#374151",
        "text_light": "#D1D5DB"
    }
    
    # Fuentes
    FONT_FAMILY = "Segoe UI"
    FONT_FALLBACK = "Calibri"
    
    @staticmethod
    def get_font(size=10, bold=False, family=None):
        """Obtiene una fuente configurada"""
        if family is None:
            family = Theme.FONT_FAMILY
        
        weight = "bold" if bold else "normal"
        
        try:
            return tkFont.Font(family=family, size=size, weight=weight)
        except:
            # Fallback si Segoe UI no está disponible
            return tkFont.Font(family=Theme.FONT_FALLBACK, size=size, weight=weight)
    
    # Fuentes específicas
    @staticmethod
    def font_header():
        """Fuente para encabezados"""
        return Theme.get_font(18, bold=True)
    
    @staticmethod
    def font_title():
        """Fuente para títulos"""
        return Theme.get_font(14, bold=True)
    
    @staticmethod
    def font_subtitle():
        """Fuente para subtítulos"""
        return Theme.get_font(12, bold=True)
    
    @staticmethod
    def font_normal():
        """Fuente normal"""
        return Theme.get_font(10)
    
    @staticmethod
    def font_small():
        """Fuente pequeña"""
        return Theme.get_font(9)
    
    @staticmethod
    def font_button():
        """Fuente para botones"""
        return Theme.get_font(10, bold=True)
    
    # Estilos de widgets
    @staticmethod
    def style_button_primary():
        """Estilo para botones primarios"""
        return {
            "bg": Theme.PRIMARY_COLOR,
            "fg": "white",
            "font": Theme.font_button(),
            "bd": 0,
            "cursor": "hand2",
            "activebackground": Theme.PRIMARY_DARK,
            "activeforeground": "white",
            "padx": 15,
            "pady": 8,
            "relief": "flat"
        }
    
    @staticmethod
    def style_button_secondary():
        """Estilo para botones secundarios"""
        return {
            "bg": Theme.PANEL_BG,
            "fg": Theme.TEXT_COLOR,
            "font": Theme.font_button(),
            "bd": 1,
            "cursor": "hand2",
            "activebackground": Theme.BACKGROUND,
            "activeforeground": Theme.TEXT_COLOR,
            "padx": 15,
            "pady": 8,
            "relief": "solid",
            "borderwidth": 1
        }
    
    @staticmethod
    def style_button_danger():
        """Estilo para botones de peligro/eliminar"""
        return {
            "bg": Theme.ERROR_COLOR,
            "fg": "white",
            "font": Theme.font_button(),
            "bd": 0,
            "cursor": "hand2",
            "activebackground": "#DC2626",
            "activeforeground": "white",
            "padx": 15,
            "pady": 8,
            "relief": "flat"
        }
    
    @staticmethod
    def style_button_success():
        """Estilo para botones de éxito/guardar"""
        return {
            "bg": Theme.SUCCESS_COLOR,
            "fg": "white",
            "font": Theme.font_button(),
            "bd": 0,
            "cursor": "hand2",
            "activebackground": "#16A34A",
            "activeforeground": "white",
            "padx": 15,
            "pady": 8,
            "relief": "flat"
        }
    
    @staticmethod
    def style_entry():
        """Estilo para campos de entrada"""
        return {
            "bg": Theme.PANEL_BG,
            "fg": Theme.TEXT_COLOR,
            "font": Theme.font_normal(),
            "bd": 1,
            "relief": "solid",
            "borderwidth": 1,
            "insertbackground": Theme.PRIMARY_COLOR
        }
    
    @staticmethod
    def style_label():
        """Estilo para etiquetas"""
        return {
            "bg": Theme.BACKGROUND,
            "fg": Theme.TEXT_COLOR,
            "font": Theme.font_normal()
        }
    
    @staticmethod
    def style_label_dark():
        """Estilo para etiquetas en fondo oscuro"""
        return {
            "bg": Theme.PANEL_BG,
            "fg": Theme.TEXT_COLOR,
            "font": Theme.font_normal()
        }
    
    @staticmethod
    def style_frame():
        """Estilo para frames generales"""
        return {
            "bg": Theme.BACKGROUND
        }
    
    @staticmethod
    def style_frame_panel():
        """Estilo para frames de panel"""
        return {
            "bg": Theme.PANEL_BG
        }
    
    @staticmethod
    def create_card_style():
        """Retorna un diccionario con estilo de tarjeta"""
        return {
            "bg": Theme.PANEL_BG,
            "relief": "flat",
            "borderwidth": 1,
            "highlightthickness": 0
        }


class DarkTheme(Theme):
    """Tema oscuro del sistema"""
    
    PRIMARY_COLOR = "#3B82F6"
    PRIMARY_DARK = "#1E40AF"
    BACKGROUND = "#1F2937"
    PANEL_BG = "#2D3748"
    TEXT_COLOR = "#F3F4F6"
    TEXT_LIGHT = "#D1D5DB"
    BORDER_COLOR = "#374151"
    SIDEBAR_BG = "#111827"
    
    @staticmethod
    def style_entry():
        """Estilo para campos de entrada en modo oscuro"""
        return {
            "bg": DarkTheme.PANEL_BG,
            "fg": DarkTheme.TEXT_COLOR,
            "font": Theme.font_normal(),
            "bd": 1,
            "relief": "solid",
            "borderwidth": 1,
            "insertbackground": DarkTheme.PRIMARY_COLOR
        }
    
    @staticmethod
    def style_button_primary():
        """Estilo para botones primarios en modo oscuro"""
        return {
            "bg": DarkTheme.PRIMARY_COLOR,
            "fg": "white",
            "font": Theme.font_button(),
            "bd": 0,
            "cursor": "hand2",
            "activebackground": DarkTheme.PRIMARY_DARK,
            "activeforeground": "white",
            "padx": 15,
            "pady": 8,
            "relief": "flat"
        }


# Información del sistema
SYSTEM_INFO = {
    "nombre": "Sistema Académico",
    "version": "1.0.0",
    "autor": "Desarrollo",
    "institucion": "Instituto Académico",
    "lenguaje": "Python 3.x",
    "framework": "Tkinter",
    "base_datos": "SQLite"
}
