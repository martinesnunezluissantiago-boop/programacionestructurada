# Sistema Académico - Aplicación Profesional en Tkinter

## 📋 Descripción

Sistema de gestión académica desarrollado en **Python con Tkinter**, con interfaz moderna y profesional inspirada en aplicaciones empresariales como Microsoft Teams, Office y sistemas ERP.

## ✨ Características

### Interfaz Profesional
- ✅ Barra superior con logo, usuario conectado y hora actualizada
- ✅ Menú lateral izquierdo con acceso rápido
- ✅ Barra inferior de estado del sistema
- ✅ Paleta de colores elegante y moderna
- ✅ Fuente Segoe UI (con fallback a Calibri)

### Módulos Principales

#### 📊 Dashboard
- Panel principal con estadísticas
- Tarjetas de información (Estudiantes, Docentes, Cursos, Matrículas, Documentos)
- Actualización en tiempo real

#### 👨 Gestión de Estudiantes
- CRUD completo (Crear, Leer, Actualizar, Eliminar)
- Búsqueda en tiempo real
- Tabla con columnas organizadas
- Información: Nombre, Apellido, Cédula, Email, Carrera, Semestre

#### 👨‍🏫 Gestión de Docentes
- Registro completo de docentes
- Especialidad, Email, Teléfono
- Estado activo/inactivo

#### 📚 Gestión de Cursos
- Código, Nombre, Créditos
- Asignación de docentes
- Horarios

#### 📝 Gestión de Matrículas
- Registro de estudiantes en cursos
- Seguimiento del estado
- Fechas de matrícula

#### 📊 Gestión de Notas
- Registro de calificaciones
- Cálculo automático de promedios
- Estado: Aprobado/Desaprobado

#### 📂 Documentos Académicos
- Editor de texto integrado
- Contador de caracteres y palabras
- Exportación a PDF
- Impresión de documentos
- Guardar documentos en BD

#### 📊 Reportes
- Exportación a PDF
- Exportación a Excel
- Impresión
- Filtros por tipo

#### ⚙️ Configuración
- Modo Claro/Oscuro
- Idioma (Español, English, Português)
- Control de notificaciones
- Respaldo y restauración de BD

### Base de Datos
- ✅ SQLite integrado
- ✅ Tablas automáticas
- ✅ Relaciones entre entidades
- ✅ Datos de ejemplo incluidos

### Menú Archivo
- Nuevo documento
- Abrir archivo
- Guardar
- Guardar como
- Exportar PDF
- Imprimir
- Salir

## 🚀 Instalación

### Requisitos
- Python 3.8 o superior
- Tkinter (incluido en Python)
- Pillow (para imágenes)
- ReportLab (para PDF)
- openpyxl (para Excel)

### Pasos de instalación

1. **Clonar o descargar el proyecto**
```bash
cd c:\Users\PC-02\Documents\tkinder\sistema_academico
```

2. **Crear entorno virtual (opcional pero recomendado)**
```bash
python -m venv venv
venv\Scripts\activate
```

3. **Instalar dependencias**
```bash
pip install pillow reportlab openpyxl
```

4. **Ejecutar la aplicación**
```bash
python main.py
```

## 🔐 Credenciales de Acceso

**Usuario:** admin  
**Contraseña:** 1234

Nota: Las credenciales están configuradas en la base de datos y pueden modificarse posteriormente.

## 📁 Estructura del Proyecto

```
sistema_academico/
├── main.py                      # Punto de entrada
├── README.md                    # Este archivo
├── sistema_academico.db         # Base de datos SQLite
├── modules/
│   ├── __init__.py             # Inicializador del paquete
│   ├── database.py             # Gestión de base de datos
│   ├── styles.py               # Estilos y temas
│   ├── utils.py                # Utilidades generales
│   ├── login.py                # Ventana de login
│   ├── dashboard.py            # Panel principal
│   ├── estudiantes.py          # Gestión de estudiantes
│   ├── docentes.py             # Gestión de docentes
│   ├── cursos.py               # Gestión de cursos
│   ├── matriculas.py           # Gestión de matrículas
│   ├── notas.py                # Gestión de notas
│   ├── reportes.py             # Reportes y exportación
│   ├── documentos.py           # Editor académico
│   └── configuracion.py        # Configuración del sistema
└── assets/                      # Recursos (imágenes, etc.)
```

## 🎨 Paleta de Colores

| Elemento | Color | Código |
|----------|-------|--------|
| Principal | Azul | #2563EB |
| Oscuro | Azul Oscuro | #1E3A8A |
| Fondo | Gris Claro | #F3F4F6 |
| Panel | Blanco | #FFFFFF |
| Texto | Gris | #374151 |
| Éxito | Verde | #22C55E |
| Advertencia | Naranja | #F59E0B |
| Error | Rojo | #EF4444 |

## 🔄 Uso de la Aplicación

### Primera vez
1. Ejecutar `main.py`
2. Iniciar sesión con admin/1234
3. Aparecerá el Dashboard
4. Navegar usando el menú lateral

### Gestión de Estudiantes
1. Ir a "Estudiantes" en el menú
2. Clic en "Nuevo" para agregar estudiante
3. Completar formulario
4. Buscar usando la barra de búsqueda
5. Doble clic para editar
6. Clic en "Eliminar" para desactivar

### Crear Documentos
1. Ir a "Documentos"
2. Completar título, materia y autor
3. Escribir contenido
4. Ver contadores de caracteres/palabras
5. Guardar o Exportar PDF

### Generar Reportes
1. Ir a "Reportes"
2. Seleccionar tipo de reporte
3. Exportar a PDF o Excel
4. O imprimir directamente

## 🛠️ Desarrollo y Personalización

### Agregar nuevo módulo

1. Crear archivo `nuevo_modulo.py` en `modules/`
2. Crear clase que herede de un módulo base
3. Importar en `main.py`
4. Agregar a lista de módulos

### Modificar estilos

Editar `modules/styles.py`:
```python
# Cambiar colores
PRIMARY_COLOR = "#2563EB"  # Tu color aquí

# Cambiar fuente
FONT_FAMILY = "Segoe UI"   # O tu fuente preferida
```

### Agregar nuevas tablas a BD

Editar `modules/database.py` en método `init_database()`:
```python
cursor.execute('''
    CREATE TABLE IF NOT EXISTS nueva_tabla (
        id INTEGER PRIMARY KEY,
        ...
    )
''')
```

## 📦 Dependencias

```
Pillow>=9.0.0          # Procesamiento de imágenes
reportlab>=4.0.0       # Generación de PDF
openpyxl>=3.0.0        # Exportación a Excel
```

## 🐛 Solución de Problemas

### Error: "No module named 'tkinter'"
- En Linux: `sudo apt-get install python3-tk`
- En Mac: Tkinter viene incluido

### Error: "No module named 'reportlab'"
- Ejecutar: `pip install reportlab`

### Error: "No se encuentra la BD"
- Se crea automáticamente al ejecutar la app
- Verificar permisos de carpeta

## 📝 Notas Importantes

1. **Respaldos**: Hacer respaldos periódicos de `sistema_academico.db`
2. **Usuarios**: Cambiar contraseña por defecto en configuración
3. **Datos**: Usar "Eliminar" solo marca como inactivo, no borra
4. **Exportación**: Los PDF se guardan en la carpeta del usuario

## 🤝 Contribuciones

Para mejorar la aplicación:
1. Identificar mejoras o bugs
2. Crear nuevos módulos si es necesario
3. Mantener estructura y estilos
4. Documentar cambios

## 📄 Licencia

Este proyecto es de código abierto para uso académico y educativo.

## 👨‍💻 Autor

Sistema Académico v1.0
Desarrollo Educativo

---

**Última actualización:** 2024  
**Versión:** 1.0.0
