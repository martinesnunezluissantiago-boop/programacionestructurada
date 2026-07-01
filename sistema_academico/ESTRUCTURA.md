# 📁 Estructura del Proyecto Sistema Académico

## Descripción General
Este proyecto es una aplicación de gestión académica profesional desarrollada en Python con Tkinter.

```
sistema_academico/
│
├── 📄 main.py                          ⭐ ARCHIVO PRINCIPAL - Ejecutar aquí
│
├── 📋 Documentación
│   ├── README.md                       # Documentación completa
│   ├── GUIA_RAPIDA.md                  # Guía de uso rápido
│   └── ESTRUCTURA.md                   # Este archivo
│
├── 🔧 Configuración
│   ├── requirements.txt                # Dependencias Python
│   ├── config.json                     # Configuración por defecto
│   ├── instalar.bat                    # Script de instalación (Windows)
│   └── ejecutar.bat                    # Script para ejecutar (Windows)
│
├── 💾 Base de Datos
│   └── sistema_academico.db            # Se crea automáticamente
│
└── 📦 modules/                         # Módulos de la aplicación
    ├── __init__.py                     # Inicializador del paquete
    │
    ├── 🎨 Estilos
    │   └── styles.py                   # Temas, colores y fuentes
    │
    ├── 🗄️ Base de Datos
    │   └── database.py                 # Gestor SQLite
    │
    ├── 🛠️ Utilidades
    │   └── utils.py                    # Funciones auxiliares
    │
    ├── 🔐 Autenticación
    │   └── login.py                    # Ventana de login
    │
    ├── 📊 Módulos Principales
    │   ├── dashboard.py                # Panel principal
    │   ├── estudiantes.py              # CRUD de estudiantes
    │   ├── docentes.py                 # CRUD de docentes
    │   ├── cursos.py                   # CRUD de cursos
    │   ├── matriculas.py               # Gestión de matrículas
    │   ├── notas.py                    # Registro de notas
    │   ├── reportes.py                 # Reportes y exportación
    │   ├── documentos.py               # Editor académico
    │   └── configuracion.py            # Configuración del sistema
    │
    └── 📂 assets/                      # Recursos (imágenes, iconos)
        └── (por agregar)
```

## 🔑 Archivos Principales

### main.py
**Responsabilidad:** Punto de entrada de la aplicación  
**Contenido:**
- Clase `SistemaAcademico`: interfaz principal
- Barra superior con usuario y hora
- Menú lateral izquierdo
- Gestión de cambio de paneles
- Carga de todos los módulos

**Cómo funciona:**
1. Inicia ventana de login
2. Autentica usuario
3. Crea interfaz principal
4. Carga módulos dinámicamente
5. Permite navegación entre secciones

---

## 📦 Módulos Explicados

### modules/database.py
**Responsabilidad:** Gestión completa de la base de datos SQLite  
**Tablas creadas:**
- usuarios
- estudiantes
- docentes
- cursos
- matriculas
- notas
- documentos
- configuracion

**Funciones principales:**
- `get_connection()` - Obtener conexión
- `init_database()` - Crear tablas
- `autenticar_usuario()` - Login
- `ejecutar_query()` - Consultas SELECT
- `ejecutar_update()` - INSERT, UPDATE, DELETE
- Operaciones CRUD para cada entidad

---

### modules/styles.py
**Responsabilidad:** Centralizar estilos y temas  
**Contenido:**
- Clase `Theme`: Colores y estilos claros
- Clase `DarkTheme`: Tema oscuro
- Paleta de colores profesionales
- Funciones para obtener fuentes
- Estilos predefinidos para botones, campos, etc.

**Colores principales:**
```
PRIMARY: #2563EB (Azul)
DARK: #1E3A8A (Azul oscuro)
BACKGROUND: #F3F4F6 (Gris claro)
PANEL: #FFFFFF (Blanco)
TEXT: #374151 (Gris oscuro)
SUCCESS: #22C55E (Verde)
ERROR: #EF4444 (Rojo)
WARNING: #F59E0B (Naranja)
```

---

### modules/utils.py
**Responsabilidad:** Funciones de utilidad común  
**Clases:**
- `Utils` - Funciones generales
- `AnimationHelper` - Efectos visuales
- `ProgressBar` - Barra de progreso

**Funciones útiles:**
- `obtener_hora_actual()` - Hora formateada
- `validar_email()` - Validar email
- `exportar_a_pdf()` - Generar PDF
- `exportar_a_excel()` - Generar Excel
- `contar_palabras()` / `contar_caracteres()` - Contadores
- `mostrar_mensaje_exito()` - Mensajes

---

### modules/login.py
**Responsabilidad:** Ventana de autenticación  
**Características:**
- Interfaz profesional
- Validación de usuario/contraseña
- Generación de token
- Registro de hora de ingreso

**Flujo:**
1. Mostrar formulario
2. Validar entrada
3. Consultar BD
4. Generar token
5. Retornar usuario

---

### modules/dashboard.py
**Responsabilidad:** Panel principal con estadísticas  
**Contenido:**
- Tarjetas informativas
- Estadísticas en tiempo real
- Enlaces a otros módulos

**Datos mostrados:**
- Total de estudiantes
- Total de docentes
- Total de cursos
- Total de matrículas
- Total de documentos
- Reportes generados

---

### modules/estudiantes.py
**Responsabilidad:** CRUD de estudiantes  
**Funcionalidades:**
- Nuevo estudiante
- Buscar (en tiempo real)
- Editar (doble clic)
- Eliminar
- Tabla con scroll

**Campos:**
- ID
- Nombre
- Apellido
- Cédula (única)
- Email (único)
- Teléfono
- Carrera
- Semestre
- Estado

---

### modules/documentos.py
**Responsabilidad:** Editor académico  
**Características:**
- Editor de texto ScrolledText
- Contador de caracteres
- Contador de palabras
- Guardar en BD
- Exportar a PDF
- Abrir archivos
- Vista de mis documentos

**Información guardada:**
- Título
- Materia
- Autor
- Contenido
- Fecha de creación
- Ruta (si es externa)

---

### Otros módulos
- **docentes.py** - Similar a estudiantes pero para docentes
- **cursos.py** - Gestión de cursos y horarios
- **matriculas.py** - Registro de estudiantes en cursos
- **notas.py** - Calificaciones y promedios
- **reportes.py** - Exportación a PDF/Excel
- **configuracion.py** - Tema, idioma, respaldos

---

## 🔄 Flujo de Datos

```
Login (login.py)
    ↓
Autenticación (database.py)
    ↓
Interfaz Principal (main.py)
    ├→ Dashboard (dashboard.py)
    ├→ Estudiantes (estudiantes.py) → database.py
    ├→ Docentes (docentes.py) → database.py
    ├→ Cursos (cursos.py) → database.py
    ├→ Matrículas (matriculas.py) → database.py
    ├→ Notas (notas.py) → database.py
    ├→ Reportes (reportes.py) → utils.py
    ├→ Documentos (documentos.py) → database.py + utils.py
    └→ Configuración (configuracion.py)
```

---

## 🎨 Componentes UI

### Barra Superior
- Logo + Nombre del sistema (izquierda)
- Hora actualizada (derecha)
- Usuario conectado (derecha)
- Botón cerrar sesión (derecha)

### Menú Lateral
- Icono + Texto para cada opción
- 10 opciones principales
- Botón cerrar sesión al final
- Scroll si hay muchas opciones

### Área Central
- Contenido dinámico
- Cambia según opción del menú
- Transición suave

### Barra Inferior
- Estado del sistema
- Usuario conectado
- Fecha actual
- Versión

---

## 📊 Base de Datos

### Tabla usuarios
```sql
id | usuario | contraseña | nombre | rol | fecha_creacion | estado
```

### Tabla estudiantes
```sql
id | nombre | apellido | cedula | email | telefono | carrera | semestre | fecha_ingreso | estado
```

### Tabla docentes
```sql
id | nombre | apellido | cedula | email | telefono | especialidad | fecha_ingreso | estado
```

### Tabla cursos
```sql
id | codigo | nombre | creditos | docente_id | horario | descripcion | estado
```

### Tabla matriculas
```sql
id | estudiante_id | curso_id | fecha_matricula | estado
```

### Tabla notas
```sql
id | matricula_id | nota1 | nota2 | nota3 | promedio | estado | fecha_registro
```

### Tabla documentos
```sql
id | titulo | materia | autor | contenido | fecha_creacion | ruta_archivo | usuario_id
```

---

## 🚀 Ejecución

### Opción 1: Hacer doble clic en ejecutar.bat
```bash
ejecutar.bat
```

### Opción 2: Terminal
```bash
python main.py
```

### Opción 3: Desde Python IDE
```python
from main import main
main()
```

---

## ✅ Checklist de Funcionalidades

### Interfaz
- ✅ Barra superior profesional
- ✅ Menú lateral con iconos
- ✅ Barra inferior de estado
- ✅ Cambio de paneles dinámico
- ✅ Colores profesionales

### Autenticación
- ✅ Login con usuario/contraseña
- ✅ Generación de token
- ✅ Registro de hora
- ✅ Cerrar sesión

### Datos
- ✅ Base de datos SQLite
- ✅ Tablas automáticas
- ✅ Datos de ejemplo

### CRUD
- ✅ Crear registros
- ✅ Leer/Buscar
- ✅ Actualizar/Editar
- ✅ Eliminar (lógico)

### Documentos
- ✅ Editor de texto
- ✅ Contadores
- ✅ Guardar en BD
- ✅ Exportar PDF

### Reportes
- ✅ Generación de reportes
- ✅ Exportar PDF
- ✅ Exportar Excel
- ✅ Imprimir

### Utilidades
- ✅ Validaciones
- ✅ Mensajes de éxito/error
- ✅ Confirmaciones
- ✅ Búsqueda

---

## 🔧 Personalizaciones Fáciles

### Cambiar colores
Edita `modules/styles.py`:
```python
PRIMARY_COLOR = "#TU_COLOR_AQUI"
```

### Cambiar fuente
```python
FONT_FAMILY = "Tu Fuente"
```

### Agregar opción al menú
En `main.py`, agregar a `menu_items`:
```python
("🔧 Nueva Opción", "NuevaOpcion"),
```

### Cambiar credenciales
En `database.py`, método `insert_default_users()`:
```python
("nuevo_usuario", "nueva_contraseña", "Nombre", "admin")
```

---

## 📝 Notas Técnicas

- **Python:** 3.8+
- **Tkinter:** Incluido en Python
- **BD:** SQLite (archivo local)
- **Librerías:** Pillow, ReportLab, openpyxl
- **Líneas de código:** ~2000+
- **Módulos:** 11
- **Clases:** 20+

---

## 🎓 Propósito Educativo

Este proyecto es ideal para:
- Aprender Tkinter
- Entender OOP en Python
- Trabajar con SQLite
- Diseño de interfaz UI/UX
- Gestión de datos
- Exportación de reportes

---

**¡Sistema completo y listo para usar!**
