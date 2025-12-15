"""
Generador principal de CV en LaTeX
"""

import json
from typing import Dict, Any, List, Optional
from pathlib import Path

from .sections import (
    PersonalInfoSection,
    ExperienceSection,
    EducationSection,
    SkillsSection,
    PublicationsSection,
    ProjectsSection
)


class CVGenerator:
    """
    Generador de CV en LaTeX desde datos JSON
    """
    
    def __init__(self, data: Dict[str, Any], template_path: Optional[str] = None):
        """
        Inicializa el generador de CV
        
        Args:
            data: Diccionario con los datos del CV
            template_path: Ruta opcional a un template LaTeX personalizado
        """
        self.data = data
        self.template_path = template_path
        self.sections = []
    
    def add_section(self, section_class, **kwargs):
        """
        Añade una sección al CV
        
        Args:
            section_class: Clase de la sección a añadir
            **kwargs: Argumentos adicionales para la sección
        """
        section = section_class(self.data, **kwargs)
        self.sections.append(section)
        return self
    
    def get_latex_preamble(self) -> str:
        """
        Retorna el preámbulo LaTeX del documento
        
        Returns:
            str: Preámbulo LaTeX
        """
        if self.template_path:
            with open(self.template_path, 'r', encoding='utf-8') as f:
                return f.read()
        
        return r"""
\documentclass[11pt,a4paper]{article}

% Paquetes
\usepackage[utf8]{inputenc}
\usepackage[margin=2cm]{geometry}
\usepackage{hyperref}
\usepackage{enumitem}
\usepackage{titlesec}
\usepackage{parskip}
\usepackage{xcolor}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{amssymb}
\usepackage{tikz}
\usepackage{tcolorbox}
\tcbuselibrary{skins,breakable}
\usepackage{graphicx}

% Definir colores profesionales
\definecolor{primarycolor}{RGB}{0, 102, 204}      % Azul profesional
\definecolor{secondarycolor}{RGB}{51, 51, 51}     % Gris oscuro
\definecolor{accentcolor}{RGB}{230, 126, 34}      % Naranja acento
\definecolor{lightgray}{RGB}{242, 242, 242}       % Gris claro para fondos
\definecolor{darkgray}{RGB}{100, 100, 100}        % Gris para texto secundario

% Colores para categorías de habilidades
\definecolor{blue}{RGB}{68, 114, 196}             % Lenguajes de programación
\definecolor{purple}{RGB}{112, 48, 160}           % Data Science e IA
\definecolor{teal}{RGB}{0, 176, 176}              % Simulación y Modelado
\definecolor{orange}{RGB}{230, 126, 34}           % Backend/Frontend
\definecolor{green}{RGB}{76, 175, 80}             % DevOps
\definecolor{red}{RGB}{220, 57, 18}               % Herramientas

% Configuración de hyperref
\hypersetup{
    colorlinks=true,
    linkcolor=primarycolor,
    filecolor=primarycolor,      
    urlcolor=primarycolor,
    pdfauthor={CV Generator},
    pdftitle={Curriculum Vitae},
}

% Formato de secciones con color
\titleformat{\section}
  {\color{primarycolor}\Large\bfseries}
  {}
  {0em}
  {}
  [\color{primarycolor}\titlerule]

\titlespacing*{\section}{0pt}{3ex plus 1ex minus .2ex}{1.5ex plus .2ex}

\titleformat{\subsection}
  {\color{secondarycolor}\large\bfseries}
  {}
  {0em}
  {}

\titlespacing*{\subsection}{0pt}{2ex plus 1ex minus .2ex}{1ex plus .2ex}

% Sin numeración de secciones
\setcounter{secnumdepth}{0}

% Configuración de listas
\setlist{nosep, leftmargin=1.5em}
\setlist[itemize]{label=\textcolor{primarycolor}{$\bullet$}}

% Estilo de caja para experiencia/educación
\newtcolorbox{experiencebox}{
    enhanced,
    colback=white,
    colframe=primarycolor,
    colbacktitle=primarycolor,
    fonttitle=\bfseries,
    coltitle=white,
    boxrule=0.5pt,
    arc=2pt,
    left=8pt,
    right=8pt,
    top=6pt,
    bottom=6pt,
    toptitle=4pt,
    bottomtitle=4pt,
    breakable,
    beforeafter skip=8pt,
    drop fuzzy shadow,
    borderline west={3pt}{0pt}{primarycolor}
}

% Comando para crear tags/badges de tecnologías
\newcommand{\techtag}[1]{%
    \tikz[baseline=(tag.base)]{
        \node[
            rectangle,
            fill=primarycolor!15,
            draw=primarycolor,
            rounded corners=2pt,
            inner sep=3pt,
            inner ysep=2pt,
            text=primarycolor,
            font=\small\bfseries
        ] (tag) {#1};
    }%
}

% Variante de tag con color acento
\newcommand{\accenttag}[1]{%
    \tikz[baseline=(tag.base)]{
        \node[
            rectangle,
            fill=accentcolor!15,
            draw=accentcolor,
            rounded corners=2pt,
            inner sep=3pt,
            inner ysep=2pt,
            text=accentcolor,
            font=\small\bfseries
        ] (tag) {#1};
    }%
}

% Comando para tags con color personalizado (para nube de habilidades)
\newcommand{\skilltagcolor}[2]{%
    \tikz[baseline=(tag.base)]{
        \node[
            rectangle,
            fill=#1!15,
            draw=#1,
            rounded corners=2pt,
            inner sep=3pt,
            inner ysep=2pt,
            text=#1,
            font=\small\bfseries
        ] (tag) {#2};
    }%
}

% Comando personalizado para experiencia/educación
\newcommand{\cventry}[4]{%
  \subsection*{#1}
  {\bfseries #2} \hfill {\color{darkgray}\textit{#3}}\\
  {\color{darkgray}#4}
  \vspace{0.3em}
}

% Comando para información de contacto
\newcommand{\contactinfo}[2]{%
  \textcolor{primarycolor}{#1} & #2 \\
}

% Símbolos personalizados (sin fontawesome)
\newcommand{\faEnvelope}{\textcolor{primarycolor}{$\blacksquare$}}
\newcommand{\faPhone}{\textcolor{primarycolor}{$\blacksquare$}}
\newcommand{\faMapMarker}{\textcolor{primarycolor}{$\circ$}}
\newcommand{\faLanguage}{\textcolor{primarycolor}{$\star$}}
\newcommand{\faBriefcase}{\textcolor{primarycolor}{$\blacktriangleright$}}
\newcommand{\faGraduationCap}{\textcolor{primarycolor}{$\blacktriangleright$}}
\newcommand{\faLaptopCode}{\textcolor{primarycolor}{$\blacktriangleright$}}
\newcommand{\faBook}{\textcolor{primarycolor}{$\blacktriangleright$}}
\newcommand{\faProjectDiagram}{\textcolor{primarycolor}{$\blacktriangleright$}}
\newcommand{\faCode}{\textcolor{primarycolor}{\textbf{\#}}}
\newcommand{\faBrain}{\textcolor{primarycolor}{\textbf{*}}}
\newcommand{\faCube}{\textcolor{primarycolor}{\textbf{+}}}
\newcommand{\faServer}{\textcolor{primarycolor}{\textbf{=}}}
\newcommand{\faDocker}{\textcolor{primarycolor}{\textbf{@}}}
\newcommand{\faCogs}{\textcolor{primarycolor}{\textbf{\&}}}
\newcommand{\faGithub}{\textcolor{primarycolor}{\textbf{>}}}

\begin{document}

\pagestyle{plain}
"""
    
    def get_latex_postamble(self) -> str:
        """
        Retorna el postámbulo LaTeX del documento
        
        Returns:
            str: Postámbulo LaTeX
        """
        return r"""
\end{document}
"""
    
    def generate(self) -> str:
        """
        Genera el código LaTeX completo del CV
        
        Returns:
            str: Código LaTeX del CV
        """
        latex_code = self.get_latex_preamble()
        
        # Renderizar todas las secciones
        for section in self.sections:
            latex_code += section.render()
            latex_code += "\n"
        
        latex_code += self.get_latex_postamble()
        
        return latex_code
    
    def save(self, output_path: str):
        """
        Guarda el CV en un archivo .tex
        
        Args:
            output_path: Ruta donde guardar el archivo
        """
        latex_code = self.generate()
        
        output_file = Path(output_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(latex_code)
        
        print(f"✓ CV guardado en: {output_path}")
    
    @classmethod
    def from_json_file(cls, json_path: str, template_path: Optional[str] = None):
        """
        Crea un generador de CV desde un archivo JSON
        
        Args:
            json_path: Ruta al archivo JSON con los datos
            template_path: Ruta opcional a un template LaTeX personalizado
            
        Returns:
            CVGenerator: Instancia del generador
        """
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        return cls(data, template_path)
    
    def build_default_cv(self):
        """
        Construye un CV con todas las secciones por defecto
        
        Returns:
            self: Para encadenar métodos
        """
        from .sections import LanguagesSection, ProfileChartSection
        
        self.add_section(PersonalInfoSection)
        self.add_section(ProfileChartSection)
        self.add_section(ExperienceSection)
        self.add_section(EducationSection)
        self.add_section(SkillsSection)
        self.add_section(PublicationsSection)
        self.add_section(LanguagesSection)
        self.add_section(ProjectsSection)
        
        return self
