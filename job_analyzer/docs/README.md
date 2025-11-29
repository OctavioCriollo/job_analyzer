# Image Analyzer Monitor

Sistema de monitoreo que detecta nuevas imágenes en un directorio y las analiza usando Claude Code.

## Características

- Monitoreo automático de directorio
- Dos modos de operación: interactivo y automatizado
- Análisis detallado en español de imágenes (ofertas de trabajo, documentos, capturas, etc.)
- Usa tu suscripción de Claude Code Pro (sin API key adicional)
- Compatible con: jpg, jpeg, png, gif, webp
- Auto-instalación de entorno virtual en primera ejecución
- Completamente portátil

## Estructura del Proyecto

```
job_analyzer/
├── docs/                          # Documentación
│   ├── README.md
│   └── image_analysis_prompt.md   # Plantilla de análisis
│
├── src/                           # Código fuente
│   ├── monitor_interactive.py     # Monitor interactivo
│   ├── monitor.py                 # Monitor automatizado
│   └── analyze_with_claude.py     # Analizador automatizado
│
├── data/                          # Datos y logs
│   └── processed_images.json      # Registro de imágenes procesadas
│
├── venv/                          # Entorno virtual (auto-creado)
├── requirements.txt               # Dependencias (vacío - usa Python estándar)
├── start_interactive.sh           # Iniciar modo interactivo
└── start.sh                       # Iniciar modo automatizado
```

## Instalación en Nueva PC

1. **Copia la carpeta completa** `job_analyzer/` (puedes excluir `venv/` y `data/`)
2. **Asegúrate de tener instalado:**
   - Python 3
   - Claude Code CLI
   - Git Bash (en Windows)
3. **Ejecuta el modo que prefieras:**
   ```bash
   bash start_interactive.sh
   ```
   o
   ```bash
   bash start.sh
   ```

En la **primera ejecución**, se instalará automáticamente:
- Entorno virtual de Python
- Dependencias necesarias (ninguna por ahora)

En ejecuciones siguientes, va directo al programa.

## Modos de Operación

### Modo 1: Interactivo (Recomendado)

Detecta nuevas imágenes y abre una sesión interactiva de Claude Code donde puedes conversar sobre la imagen.

**Iniciar:**
```bash
cd job_analyzer
bash start_interactive.sh
```

**Ventajas:**
- Control total sobre el análisis
- Puedes hacer preguntas y pedir aclaraciones
- Conversación natural con Claude
- Múltiples sesiones simultáneas

**Cómo funciona:**
1. Coloca una imagen en el directorio especificado
2. El monitor detecta la imagen (cada 5 segundos)
3. Se abre una nueva ventana de Claude Code
4. Claude analiza la imagen en español siguiendo el prompt
5. Puedes seguir conversando sobre la imagen

### Modo 2: Automatizado

Detecta nuevas imágenes, las analiza automáticamente y guarda el resultado en archivos Markdown.

**Iniciar:**
```bash
cd job_analyzer
bash start.sh
```

**Ventajas:**
- Completamente automatizado
- Guarda análisis en archivos `.md`
- No requiere tu atención
- Ideal para procesar muchas imágenes

**Cómo funciona:**
1. Coloca imágenes en el directorio especificado
2. El monitor detecta las imágenes
3. Analiza automáticamente cada una
4. Guarda los análisis en `analysis/analysis_[nombre]_[timestamp].md`

## Configuración del Análisis

El análisis se configura editando el archivo `docs/image_analysis_prompt.md`.

**Características del análisis:**
- En español
- Formato narrativo y profesional
- Sin emojis
- Enfocado en contenido, no en diseño
- Estructura completa:
  1. Identificación del contenido
  2. Contenido principal
  3. Análisis de contenido
  4. Evaluación profesional
  5. Datos clave estructurados
  6. Contexto y recomendaciones

## Personalización

### Cambiar el intervalo de monitoreo

Edita `CHECK_INTERVAL` en los archivos Python:
```python
CHECK_INTERVAL = 5  # segundos
```

### Agregar tipos de imagen

Edita la lista `image_extensions` en los archivos Python:
```python
image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.webp']
```

### Modificar el prompt de análisis

Edita `docs/image_analysis_prompt.md` según tus necesidades.

## Solución de Problemas

### El entorno virtual no se crea automáticamente
- Verifica que Python 3 esté instalado: `python --version`
- Intenta crearlo manualmente: `python -m venv venv`

### Claude no responde en español
- Verifica que el archivo `docs/image_analysis_prompt.md` exista
- Asegúrate de que el prompt tenga las instrucciones en español

### Las imágenes no se detectan
- Verifica que estés colocando las imágenes en el directorio correcto
- Revisa que el monitor esté ejecutándose (debe decir "Monitoring: ...")

### El monitor no encuentra archivos
- Asegúrate de ejecutar desde el directorio `job_analyzer`
- Verifica que la estructura de directorios sea correcta

## Notas

- Los análisis en modo automatizado se guardan en el directorio donde están las imágenes (`../analysis/`)
- El log de imágenes procesadas se guarda en `data/processed_images.json`
- Puedes ejecutar ambos modos simultáneamente en diferentes directorios
- El proyecto es completamente portátil - solo copia la carpeta a otra PC y ejecuta

## Créditos

Usa Claude Code CLI de Anthropic para realizar los análisis.
