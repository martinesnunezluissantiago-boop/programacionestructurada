# Guía de Uso Rápido - Sistema Académico

## 🚀 Inicio Rápido

### 1. Instalación Inicial
```bash
# Abrir la carpeta en terminal y ejecutar:
instalar.bat
```

### 2. Ejecutar la Aplicación
```bash
ejecutar.bat
# O directamente:
python main.py
```

### 3. Credenciales por Defecto
- **Usuario:** admin
- **Contraseña:** 1234

---

## 📖 Flujo de Trabajo Típico

### A. Gestión de Estudiantes

1. **Registrar nuevo estudiante**
   - Menú → Estudiantes → Botón "📄 Nuevo"
   - Llenar formulario con datos
   - Guardar

2. **Buscar estudiante**
   - Usar barra de búsqueda
   - Escribir nombre o cédula
   - Resultados en tiempo real

3. **Editar estudiante**
   - Doble clic en fila de tabla
   - O seleccionar + botón "✏️ Editar"
   - Actualizar datos

4. **Eliminar estudiante**
   - Seleccionar estudiante
   - Botón "🗑️ Eliminar"
   - Confirmar acción

---

### B. Crear Documento Académico

1. **Ir a Documentos**
   - Menú lateral → Documentos

2. **Completar formulario**
   - Título: Nombre del documento
   - Materia: Asignatura relacionada
   - Autor: Se completa automáticamente

3. **Escribir contenido**
   - Escribir en el editor
   - Ver contadores en tiempo real

4. **Guardar**
   - Botón "💾 Guardar"
   - Se guarda en base de datos

5. **Exportar a PDF**
   - Botón "📤 Exportar PDF"
   - Elegir ubicación
   - Se crea archivo PDF

---

### C. Generar Reportes

1. **Ir a Reportes**
   - Menú lateral → Reportes

2. **Seleccionar tipo**
   - Estudiantes
   - Docentes
   - Calificaciones
   - Matrículas
   - Desempeño

3. **Exportar**
   - Botón "📤 Exportar PDF" o "📊 Exportar Excel"
   - Seleccionar ubicación
   - El archivo se crea automáticamente

---

## 🎯 Tareas Comunes

### ✏️ Registrar Notas
1. Menú → Notas
2. Seleccionar matrícula
3. Ingresar 3 notas
4. El promedio se calcula automáticamente
5. Guardar

### 📝 Crear Matrícula
1. Menú → Matrículas
2. Seleccionar estudiante
3. Seleccionar curso
4. Confirmar
5. El sistema genera la matrícula

### 📚 Crear Curso
1. Menú → Cursos
2. Botón "📄 Nuevo"
3. Ingresa datos (código, nombre, créditos)
4. Asignar docente
5. Guardar

---

## ⚙️ Configuración

### Cambiar Tema
1. Menú → Configuración
2. Sección "Apariencia"
3. Seleccionar "Modo Claro" o "Modo Oscuro"
4. Guardar cambios

### Cambiar Idioma
1. Menú → Configuración
2. Seleccionar idioma
3. Guardar cambios

### Respaldar Base de Datos
1. Menú → Configuración
2. Sección "Base de Datos"
3. Botón "🔄 Respaldar"
4. Elegir ubicación

---

## 🔒 Seguridad

### Cambiar Contraseña
- Función en desarrollo
- Contactar al administrador

### Cerrar Sesión
- Botón "🚪 Cerrar Sesión" en barra superior
- O en menú lateral
- Automáticamente al cerrar la aplicación

---

## 📊 Estadísticas y Dashboard

En la pantalla principal ves:

| Tarjeta | Información |
|--------|-------------|
| 👨 Estudiantes | Total de estudiantes activos |
| 👨‍🏫 Docentes | Total de docentes activos |
| 📚 Cursos | Total de cursos disponibles |
| 📝 Matrículas | Total de matrículas activas |
| 📂 Documentos | Total de documentos guardados |

---

## 💡 Consejos

1. **Respaldos**: Realiza respaldos periódicos (Configuración → Base de Datos)
2. **Búsqueda**: Usa la búsqueda en tiempo real para encontrar rápido
3. **PDF**: Los PDF se guardan en tu carpeta descargas por defecto
4. **Atajos**: Algunos botones tienen funciones de arrastrar para agilizar

---

## ❓ Preguntas Frecuentes

**P: ¿Perdí mi contraseña?**  
R: Reinicia la BD con las credenciales por defecto (admin/1234)

**P: ¿Cómo hago respaldo?**  
R: Configuración → Base de Datos → Respaldar

**P: ¿Puedo cambiar los colores?**  
R: Edita `modules/styles.py` (requiere conocimiento de Python)

**P: ¿Se puede usar sin internet?**  
R: Sí, es una aplicación local sin conexión necesaria

**P: ¿Cómo agrego más usuarios?**  
R: Base de datos → tabla "usuarios" (acceso directo)

---

## 🆘 Troubleshooting

### La aplicación no inicia
1. Verifica Python: `python --version`
2. Instala dependencias: `instalar.bat`
3. Revisa permisos de carpeta

### Error de base de datos
1. Verifica que no esté bloqueada por otro proceso
2. Cierra completamente la aplicación
3. Intenta de nuevo

### Problemas con PDF/Excel
1. Instala las librerías: `pip install reportlab openpyxl`
2. Reinicia la aplicación
3. Intenta exportar de nuevo

---

**¡Cualquier duda consulta el README.md!**
