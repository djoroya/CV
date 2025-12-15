# CV Generator

Sistema modular para generar CVs **profesionales y estilizados** en LaTeX desde datos estructurados en JSON.

## ✨ Novedades v2.1 - Tags y Cajas Profesionales

- 🏷️ **Tags/badges** para tecnologías y habilidades
- 📦 **Cajas visuales** para cada experiencia y educación
- 🎨 **Diseño moderno** con bordes y sombras
- 💡 **Mayor escaneabilidad** con elementos visuales destacados
- 🔄 **Dos estilos de tags** disponibles (primario y acento)

## ✨ Novedades v2.0 - Diseño Profesional

- 🎨 **Colores profesionales** con esquema azul/naranja
- 📐 **Diseño moderno** con iconos y símbolos visuales
- 🎯 **Mejor legibilidad** con espaciado optimizado
- 💼 **Aspecto profesional** listo para enviar a empresas
- 🔗 **Enlaces activos** con colores distintivos

## 📋 Características

- ✅ Generación automática de CV en LaTeX desde JSON
- ✅ Sistema modular de secciones personalizable
- ✅ Escape automático de caracteres especiales LaTeX
- ✅ Templates personalizables
- ✅ Compilación automática a PDF
- ✅ Secciones predefinidas:
  - Información personal
  - Experiencia profesional
  - Educación
  - Habilidades técnicas
  - Publicaciones
  - Proyectos y repositorios

## 🚀 Instalación

### Requisitos

```bash
# Python 3.6+
python --version

# LaTeX (para compilar a PDF)
sudo apt-get install texlive-latex-base texlive-latex-extra texlive-fonts-recommended
```

### Instalación del proyecto

```bash
# Clonar o descargar el proyecto
cd /ruta/al/proyecto

# (Opcional) Crear entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

## 📖 Uso

### Uso básico

```bash
# Generar CV completo desde data.json
python generate_cv.py data.json -o CVs/mi_cv.tex

# Generar y compilar automáticamente a PDF
python generate_cv.py data.json -o CVs/mi_cv.tex --compile
```

### Opciones avanzadas

```bash
# Usar solo secciones específicas
python generate_cv.py data.json -o CVs/mi_cv.tex --sections personal experience education

# Usar un template personalizado
python generate_cv.py data.json -o CVs/mi_cv.tex --template templates/custom.tex

# Ver ayuda
python generate_cv.py --help
```

### Desde Python

```python
from cv_generator import CVGenerator

# Cargar desde JSON
generator = CVGenerator.from_json_file('data.json')

# Construir CV con todas las secciones
generator.build_default_cv()

# O añadir secciones manualmente
# generator.add_section(PersonalInfoSection)
# generator.add_section(ExperienceSection)

# Guardar
generator.save('mi_cv.tex')

# O obtener el código LaTeX
latex_code = generator.generate()
print(latex_code)
```

## 📁 Estructura del proyecto

```
.
├── cv_generator/
│   ├── __init__.py
│   ├── base_section.py      # Clase base para secciones
│   ├── cv_generator.py      # Generador principal
│   └── sections/
│       ├── __init__.py
│       ├── personal_info.py
│       ├── experience.py
│       ├── education.py
│       ├── skills.py
│       ├── publications.py
│       ├── projects.py
│       └── languages.py
├── CVs/                     # Carpeta de CVs generados
│   ├── cv.tex
│   └── cv.pdf
├── generate_cv.py           # Script principal
├── examples.py              # Ejemplos de uso en Python
├── generate_examples.sh     # Script para generar múltiples CVs
├── data.json               # Datos del CV
└── README.md
```

## 📝 Formato del JSON

El archivo JSON debe seguir esta estructura:

```json
{
  "personal_info": {
    "full_name": "Tu Nombre",
    "date_of_birth": "YYYY-MM-DD",
    "address": {...},
    "contact": {...},
    "languages": [...]
  },
  "work_experience": [...],
  "education": [...],
  "skills": {...},
  "publications": [...],
  "projects": [...],
  "repositories_and_links": [...]
}
```

Ver `data.json` para un ejemplo completo.

## 🎨 Personalización

### Cambiar colores del CV

Los colores están definidos en el template LaTeX. Para personalizarlos, edita `cv_generator/cv_generator.py`:

```latex
% Definir colores profesionales
\definecolor{primarycolor}{RGB}{0, 102, 204}      % Azul profesional
\definecolor{secondarycolor}{RGB}{51, 51, 51}     % Gris oscuro
\definecolor{accentcolor}{RGB}{230, 126, 34}      % Naranja acento
\definecolor{darkgray}{RGB}{100, 100, 100}        % Gris para texto secundario
```

**Esquemas de color sugeridos:**

```latex
% Profesional Azul-Verde
\definecolor{primarycolor}{RGB}{0, 102, 153}
\definecolor{accentcolor}{RGB}{0, 153, 102}

% Elegante Negro-Dorado
\definecolor{primarycolor}{RGB}{0, 0, 0}
\definecolor{accentcolor}{RGB}{212, 175, 55}

% Moderno Púrpura
\definecolor{primarycolor}{RGB}{103, 58, 183}
\definecolor{accentcolor}{RGB}{255, 64, 129}
```

### Crear una sección personalizada

```python
from cv_generator.base_section import BaseSection

class CustomSection(BaseSection):
    def render(self) -> str:
        data = self.data.get('mi_seccion', {})
        
        latex = "\\section*{Mi Sección}\n"
        # Tu código LaTeX aquí
        
        return latex
```

### Usar templates personalizados

Crea un archivo `.tex` con tu preámbulo personalizado y úsalo:

```bash
python generate_cv.py data.json --template mi_template.tex
```

## 🔧 Compilación manual

Si prefieres compilar manualmente:

```bash
# Generar solo el .tex
python generate_cv.py data.json -o CVs/cv.tex

# Compilar a PDF
cd CVs
pdflatex cv.tex
pdflatex cv.tex  # Segunda pasada para referencias
```

## 📄 Licencia

MIT License - Siéntete libre de usar y modificar según tus necesidades.

## 🤝 Contribuir

Las contribuciones son bienvenidas. Por favor:

1. Crea una nueva rama para tu feature
2. Haz commit de tus cambios
3. Abre un Pull Request

## 📧 Contacto

Para preguntas o sugerencias, abre un issue en el repositorio.
