"""
Módulo de Base de Datos
Maneja todas las operaciones con SQLite
"""
import sqlite3
import os
from datetime import datetime
from pathlib import Path

class DatabaseManager:
    """Gestor centralizado de la base de datos SQLite"""
    
    def __init__(self, db_path="sistema_academico.db"):
        """Inicializa la conexión a la base de datos"""
        self.db_path = db_path
        self.init_database()
    
    def get_connection(self):
        """Obtiene una conexión a la base de datos"""
        return sqlite3.connect(self.db_path)
    
    def init_database(self):
        """Crea las tablas si no existen"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Tabla de Usuarios/Login
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario TEXT UNIQUE NOT NULL,
                contraseña TEXT NOT NULL,
                nombre TEXT NOT NULL,
                rol TEXT DEFAULT 'admin',
                fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                estado BOOLEAN DEFAULT 1
            )
        ''')
        
        # Tabla de Estudiantes
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS estudiantes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                apellido TEXT NOT NULL,
                cedula TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                telefono TEXT,
                carrera TEXT NOT NULL,
                semestre INTEGER DEFAULT 1,
                fecha_ingreso TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                estado TEXT DEFAULT 'Activo'
            )
        ''')
        
        # Tabla de Docentes
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS docentes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                apellido TEXT NOT NULL,
                cedula TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                telefono TEXT,
                especialidad TEXT NOT NULL,
                fecha_ingreso TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                estado TEXT DEFAULT 'Activo'
            )
        ''')
        
        # Tabla de Cursos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS cursos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                codigo TEXT UNIQUE NOT NULL,
                nombre TEXT NOT NULL,
                creditos INTEGER NOT NULL,
                docente_id INTEGER,
                horario TEXT,
                descripcion TEXT,
                estado TEXT DEFAULT 'Activo',
                FOREIGN KEY (docente_id) REFERENCES docentes(id)
            )
        ''')
        
        # Tabla de Matrículas
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS matriculas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                estudiante_id INTEGER NOT NULL,
                curso_id INTEGER NOT NULL,
                fecha_matricula TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                estado TEXT DEFAULT 'Activa',
                FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id),
                FOREIGN KEY (curso_id) REFERENCES cursos(id)
            )
        ''')
        
        # Tabla de Notas
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS notas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                matricula_id INTEGER NOT NULL,
                nota1 REAL,
                nota2 REAL,
                nota3 REAL,
                promedio REAL,
                estado TEXT DEFAULT 'Evaluación',
                fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (matricula_id) REFERENCES matriculas(id)
            )
        ''')
        
        # Tabla de Documentos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS documentos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                materia TEXT,
                autor TEXT,
                contenido TEXT,
                fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                ruta_archivo TEXT,
                usuario_id INTEGER,
                FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
            )
        ''')
        
        # Tabla de Configuración
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS configuracion (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                clave TEXT UNIQUE NOT NULL,
                valor TEXT,
                tipo TEXT DEFAULT 'text'
            )
        ''')
        
        conn.commit()
        conn.close()
        
        # Insertar usuario por defecto si no existe
        self.insert_default_users()
    
    def insert_default_users(self):
        """Inserta usuarios por defecto"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(
                "INSERT INTO usuarios (usuario, contraseña, nombre, rol) VALUES (?, ?, ?, ?)",
                ("admin", "1234", "Administrador", "admin")
            )
            conn.commit()
        except sqlite3.IntegrityError:
            # El usuario ya existe
            pass
        finally:
            conn.close()
    
    def execute_query(self, query, params=None):
        """Ejecuta una consulta de lectura"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        
        results = cursor.fetchall()
        conn.close()
        return results
    
    def execute_update(self, query, params=None):
        """Ejecuta una consulta de actualización/inserción/eliminación"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        
        conn.commit()
        conn.close()
    
    # --- OPERACIONES DE USUARIOS ---
    def autenticar_usuario(self, usuario, contraseña):
        """Autentica un usuario"""
        result = self.execute_query(
            "SELECT * FROM usuarios WHERE usuario = ? AND contraseña = ? AND estado = 1",
            (usuario, contraseña)
        )
        return result[0] if result else None
    
    def obtener_usuario_por_id(self, user_id):
        """Obtiene información del usuario"""
        result = self.execute_query(
            "SELECT * FROM usuarios WHERE id = ?",
            (user_id,)
        )
        return result[0] if result else None
    
    # --- OPERACIONES DE ESTUDIANTES ---
    def agregar_estudiante(self, nombre, apellido, cedula, email, telefono, carrera, semestre):
        """Agrega un nuevo estudiante"""
        self.execute_update(
            "INSERT INTO estudiantes (nombre, apellido, cedula, email, telefono, carrera, semestre) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (nombre, apellido, cedula, email, telefono, carrera, semestre)
        )
    
    def obtener_estudiantes(self):
        """Obtiene todos los estudiantes"""
        return self.execute_query("SELECT * FROM estudiantes WHERE estado = 'Activo' ORDER BY nombre")
    
    def actualizar_estudiante(self, est_id, nombre, apellido, email, telefono, carrera, semestre):
        """Actualiza información del estudiante"""
        self.execute_update(
            "UPDATE estudiantes SET nombre = ?, apellido = ?, email = ?, telefono = ?, carrera = ?, semestre = ? WHERE id = ?",
            (nombre, apellido, email, telefono, carrera, semestre, est_id)
        )
    
    def eliminar_estudiante(self, est_id):
        """Marca un estudiante como inactivo"""
        self.execute_update(
            "UPDATE estudiantes SET estado = 'Inactivo' WHERE id = ?",
            (est_id,)
        )
    
    def buscar_estudiantes(self, termino):
        """Busca estudiantes por nombre o cédula"""
        termino = f"%{termino}%"
        return self.execute_query(
            "SELECT * FROM estudiantes WHERE (nombre LIKE ? OR apellido LIKE ? OR cedula LIKE ?) AND estado = 'Activo'",
            (termino, termino, termino)
        )
    
    # --- OPERACIONES DE DOCENTES ---
    def agregar_docente(self, nombre, apellido, cedula, email, telefono, especialidad):
        """Agrega un nuevo docente"""
        self.execute_update(
            "INSERT INTO docentes (nombre, apellido, cedula, email, telefono, especialidad) VALUES (?, ?, ?, ?, ?, ?)",
            (nombre, apellido, cedula, email, telefono, especialidad)
        )
    
    def obtener_docentes(self):
        """Obtiene todos los docentes"""
        return self.execute_query("SELECT * FROM docentes WHERE estado = 'Activo' ORDER BY nombre")
    
    def actualizar_docente(self, doc_id, nombre, apellido, email, telefono, especialidad):
        """Actualiza información del docente"""
        self.execute_update(
            "UPDATE docentes SET nombre = ?, apellido = ?, email = ?, telefono = ?, especialidad = ? WHERE id = ?",
            (nombre, apellido, email, telefono, especialidad, doc_id)
        )
    
    def eliminar_docente(self, doc_id):
        """Marca un docente como inactivo"""
        self.execute_update(
            "UPDATE docentes SET estado = 'Inactivo' WHERE id = ?",
            (doc_id,)
        )
    
    # --- OPERACIONES DE CURSOS ---
    def agregar_curso(self, codigo, nombre, creditos, docente_id, horario, descripcion):
        """Agrega un nuevo curso"""
        self.execute_update(
            "INSERT INTO cursos (codigo, nombre, creditos, docente_id, horario, descripcion) VALUES (?, ?, ?, ?, ?, ?)",
            (codigo, nombre, creditos, docente_id, horario, descripcion)
        )
    
    def obtener_cursos(self):
        """Obtiene todos los cursos"""
        return self.execute_query("SELECT * FROM cursos WHERE estado = 'Activo' ORDER BY nombre")
    
    def actualizar_curso(self, curso_id, codigo, nombre, creditos, docente_id, horario, descripcion):
        """Actualiza información del curso"""
        self.execute_update(
            "UPDATE cursos SET codigo = ?, nombre = ?, creditos = ?, docente_id = ?, horario = ?, descripcion = ? WHERE id = ?",
            (codigo, nombre, creditos, docente_id, horario, descripcion, curso_id)
        )
    
    def eliminar_curso(self, curso_id):
        """Marca un curso como inactivo"""
        self.execute_update(
            "UPDATE cursos SET estado = 'Inactivo' WHERE id = ?",
            (curso_id,)
        )
    
    # --- OPERACIONES DE MATRÍCULAS ---
    def agregar_matricula(self, estudiante_id, curso_id):
        """Agrega una nueva matrícula"""
        self.execute_update(
            "INSERT INTO matriculas (estudiante_id, curso_id) VALUES (?, ?)",
            (estudiante_id, curso_id)
        )
    
    def obtener_matriculas(self):
        """Obtiene todas las matrículas"""
        return self.execute_query("""
            SELECT m.id, e.nombre, e.apellido, c.nombre, m.fecha_matricula, m.estado
            FROM matriculas m
            JOIN estudiantes e ON m.estudiante_id = e.id
            JOIN cursos c ON m.curso_id = c.id
            WHERE m.estado = 'Activa'
        """)
    
    # --- OPERACIONES DE NOTAS ---
    def registrar_notas(self, matricula_id, nota1, nota2, nota3):
        """Registra notas y calcula promedio"""
        promedio = (nota1 + nota2 + nota3) / 3
        estado = "Aprobado" if promedio >= 3.0 else "Desaprobado"
        
        self.execute_update(
            "INSERT INTO notas (matricula_id, nota1, nota2, nota3, promedio, estado) VALUES (?, ?, ?, ?, ?, ?)",
            (matricula_id, nota1, nota2, nota3, promedio, estado)
        )
    
    def obtener_notas(self):
        """Obtiene todas las notas"""
        return self.execute_query("""
            SELECT n.id, e.nombre, e.apellido, c.nombre, n.nota1, n.nota2, n.nota3, n.promedio, n.estado
            FROM notas n
            JOIN matriculas m ON n.matricula_id = m.id
            JOIN estudiantes e ON m.estudiante_id = e.id
            JOIN cursos c ON m.curso_id = c.id
        """)
    
    # --- OPERACIONES DE DOCUMENTOS ---
    def guardar_documento(self, titulo, materia, autor, contenido, usuario_id):
        """Guarda un documento académico"""
        self.execute_update(
            "INSERT INTO documentos (titulo, materia, autor, contenido, usuario_id) VALUES (?, ?, ?, ?, ?)",
            (titulo, materia, autor, contenido, usuario_id)
        )
    
    def obtener_documentos(self, usuario_id):
        """Obtiene documentos del usuario"""
        return self.execute_query(
            "SELECT * FROM documentos WHERE usuario_id = ? ORDER BY fecha_creacion DESC",
            (usuario_id,)
        )
    
    def obtener_estadisticas(self):
        """Obtiene estadísticas del sistema"""
        stats = {}
        
        # Contar estudiantes
        result = self.execute_query("SELECT COUNT(*) FROM estudiantes WHERE estado = 'Activo'")
        stats['estudiantes'] = result[0][0] if result else 0
        
        # Contar docentes
        result = self.execute_query("SELECT COUNT(*) FROM docentes WHERE estado = 'Activo'")
        stats['docentes'] = result[0][0] if result else 0
        
        # Contar cursos
        result = self.execute_query("SELECT COUNT(*) FROM cursos WHERE estado = 'Activo'")
        stats['cursos'] = result[0][0] if result else 0
        
        # Contar matrículas
        result = self.execute_query("SELECT COUNT(*) FROM matriculas WHERE estado = 'Activa'")
        stats['matriculas'] = result[0][0] if result else 0
        
        # Contar documentos
        result = self.execute_query("SELECT COUNT(*) FROM documentos")
        stats['documentos'] = result[0][0] if result else 0
        
        return stats
