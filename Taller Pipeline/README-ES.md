# CI/CD Pipeline Simulator - Guía de Instalación y Uso

## 🚀 Inicio Rápido

### Paso 1: Instalar Dependencias

```bash
# Windows
setup.bat

# Mac/Linux
bash setup.sh

# O instalación manual
pip install -r requirements.txt
```

### Paso 2: Ejecutar la Aplicación

```bash
python -m streamlit run main.py
```

La aplicación se abrirá automáticamente en: **http://localhost:8501**

---

## 📋 Requisitos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Verificar Python

```bash
python --version  # Debe ser 3.8 o superior
pip --version
```

---

## 🔧 Solución de Errores Comunes

### Error: "No module named 'streamlit'"

**Solución:**
```bash
pip install streamlit>=1.28.0
pip install -r requirements.txt
```

### Error: "streamlit: El término 'streamlit' no se reconoce"

**Solución:**
```bash
# Usar en lugar de streamlit directamente
python -m streamlit run main.py
```

### Error: "Puerto 8501 ya está en uso"

**Solución:**
```bash
# Usar un puerto diferente
python -m streamlit run main.py --server.port 8502
```

---

## 📁 Estructura del Proyecto

```
Taller Pipeline/
├── main.py                      # Aplicación Streamlit (ejecutar esto)
├── verify.py                    # Script de verificación
├── test.py                      # Script de prueba
├── setup.bat                    # Setup para Windows
├── setup.sh                     # Setup para Mac/Linux
├── requirements.txt             # Dependencias
│
├── data_structures/             # Estructuras de datos
│   ├── array.py                # Array de agentes
│   ├── queue.py                # Cola FIFO para jobs
│   ├── stack.py                # Pila LIFO para rollback
│   ├── linked_list.py          # Lista enlazada para etapas
│   └── log_viewer.py           # Visor de logs
│
├── pipeline/                    # Lógica del pipeline
│   ├── agent.py                # Clase Agente
│   ├── job.py                  # Clase Job
│   ├── stage.py                # Clase Stage
│   └── simulator.py            # Simulador principal
│
└── ui/                          # Componentes de interfaz
    ├── dashboard.py            # Dashboard
    ├── pipeline_viz.py         # Visualización del pipeline
    └── log_console.py          # Consola de logs
```

---

## 💡 Cómo Usar la Aplicación

### 1. Panel de Control Principal

Cuando abras la aplicación, verás:

- **Barra lateral izquierda**: Controles para enviar jobs y operaciones
- **Pestañas principales**: Vista de datos completa

### 2. Enviar un Job (Tarea)

1. En la barra lateral, rellena los campos:
   - **Nombre del Proyecto**: (ej: "mi-app")
   - **Rama**: (ej: "main")
   - **Hash del Commit**: (ej: "abc123def456")

2. Haz clic en **"📤 Enviar Job"**

### 3. Procesar Jobs

1. Haz clic en **"⚡ Procesar Jobs"**
2. Los jobs se asignarán a agentes disponibles
3. El pipeline comenzará a ejecutarse

### 4. Monitorear el Progreso

Usa las diferentes pestañas para ver:

- **📊 Dashboard**: Estado de agentes y jobs
- **🔄 Pipeline**: Flujo visual de etapas
- **📋 Jobs**: Detalles de todos los jobs
- **📺 Logs**: Logs en tiempo real
- **📤 Export**: Exportar datos

---

## 🧪 Pruebas

### Ejecutar Verificación

```bash
python verify.py
```

Esto verifica que todos los módulos se importen correctamente.

### Ejecutar Simulación de Prueba

```bash
python test.py
```

Esto ejecuta una simulación completa sin necesidad de la interfaz web.

---

## 📊 Características del Aplicación

### Array (Agentes de Ejecución)
- 4 tipos de agentes: Ubuntu, Windows, macOS, Alpine
- Cada agente puede ejecutar un job a la vez
- Seguimiento de carga y estado

### Cola (Jobs)
- Los jobs se procesan en orden FIFO
- Visualización de la posición en la cola
- Capacidad de ver detalles de cada job

### Pila (Versiones de Producción)
- Historial de versiones desplegadas
- Rollback de emergencia a versión anterior
- Historial completo de rollbacks

### Lista Enlazada (Etapas del Pipeline)
5 etapas secuenciales:
1. **Checkout** - Clona el repositorio
2. **Install** - Instala dependencias
3. **Lint** - Análisis de código
4. **Test** - Ejecuta pruebas
5. **Deploy** - Despliega a producción

### Visor de Logs
- Búsqueda por texto
- Filtrado por nivel (INFO, WARNING, ERROR, etc.)
- Filtrado por fuente y job
- Exportación a JSON o TXT

---

## ⚙️ Configuración Avanzada

### Cambiar Puerto

```bash
python -m streamlit run main.py --server.port 8502
```

### Modo Debug

```bash
python -m streamlit run main.py --logger.level=debug
```

### Ambiente Virtual (Recomendado)

```bash
# Crear ambiente virtual
python -m venv venv

# Activar (Windows)
venv\Scripts\activate

# Activar (Mac/Linux)
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar
python -m streamlit run main.py
```

---

## 📞 Solución de Problemas

Consulta el archivo **TROUBLESHOOTING.md** para:
- Problemas de instalación
- Errores de importación
- Problemas de puerto
- Debugging

---

## 📚 Documentación Completa

- **README.md** - Descripción general del proyecto
- **GETTING_STARTED.md** - Guía de inicio
- **ARCHITECTURE.md** - Arquitectura del sistema
- **API_REFERENCE.md** - Referencia completa de API
- **TROUBLESHOOTING.md** - Solución de problemas

---

## 🎓 Conceptos Clave

### Estructuras de Datos

1. **Array**: Acceso O(1) a agentes
2. **Queue**: FIFO, operaciones O(1)
3. **Stack**: LIFO, operaciones O(1)
4. **Linked List**: Conexión secuencial
5. **List**: Búsqueda y filtrado dinámico

### Patrones de Diseño

- OOP (Programación Orientada a Objetos)
- SOLID Principles
- Separation of Concerns
- State Management

---

## 📝 Ejemplo de Uso Completo

```bash
# 1. Abrir terminal y navegar al proyecto
cd "Taller Pipeline"

# 2. Instalar dependencias (primera vez)
pip install -r requirements.txt

# 3. Ejecutar la aplicación
python -m streamlit run main.py

# 4. En el navegador:
# - Ir a http://localhost:8501
# - Enviar algunos jobs
# - Hacer clic en "Procesar Jobs"
# - Ver el progreso en las diferentes pestañas

# 5. Prueba Rollback de Emergencia
# - Haz clic en "Rollback de Emergencia"
# - Verás la versión anterior en la pestaña Dashboard
```

---

## 🆘 ¿Necesitas Ayuda?

1. Ejecuta `python test.py` para verificar funcionalidad
2. Lee `TROUBLESHOOTING.md` para problemas comunes
3. Revisa la documentación en los archivos .md
4. Verifica la estructura del proyecto

---

**Última actualización**: 27 de marzo de 2026

¡Disfruta usando el CI/CD Pipeline Simulator! 🚀
