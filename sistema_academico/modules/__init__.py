"""
Paquete de módulos del Sistema Académico
"""

from modules.database import DatabaseManager
from modules.styles import Theme, SYSTEM_INFO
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

__all__ = [
    'DatabaseManager',
    'Theme',
    'SYSTEM_INFO',
    'Utils',
    'LoginWindow',
    'DashboardModule',
    'EstudiantesModule',
    'DocentesModule',
    'CursosModule',
    'MatriculasModule',
    'NotasModule',
    'ReportesModule',
    'DocumentosModule',
    'ConfiguracionModule'
]
