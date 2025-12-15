"""
Sección de perfil profesional con gráfico
"""

from typing import Dict, Any
from ..base_section import BaseSection


class ProfileChartSection(BaseSection):
    """Sección con gráfico circular del perfil profesional"""
    
    def render(self) -> str:
        """Renderiza el gráfico de perfil"""
        
        # Obtener datos del perfil o usar valores por defecto
        profile_data = self.data.get('professional_profile', {
            'scientist': 30,
            'fullstack': 35,
            'data_engineer': 35
        })
        
        scientist = profile_data.get('scientist', 30)
        fullstack = profile_data.get('fullstack', 35)
        data_engineer = profile_data.get('data_engineer', 35)
        
        # Obtener proyectos estrella
        star_projects = self.data.get('star_projects', [])
        
        latex = r"""
\section*{Resumen Profesional}

\begin{minipage}[t]{0.48\textwidth}
\subsection*{Perfil}
\vspace{0.3em}

\begin{center}
\begin{tikzpicture}[scale=1]
    % Definir variables para los porcentajes
    \def\scientistpercent{""" + str(scientist) + r"""}
    \def\fullstackpercent{""" + str(fullstack) + r"""}
    \def\dataengineerpercent{""" + str(data_engineer) + r"""}
    
    % Calcular ángulos
    \pgfmathsetmacro{\scientistangle}{\scientistpercent*3.6}
    \pgfmathsetmacro{\fullstackangle}{\fullstackpercent*3.6}
    \pgfmathsetmacro{\dataengineerangle}{\dataengineerpercent*3.6}
    
    % Dibujar el gráfico de pastel
    % Científico (Azul)
    \fill[primarycolor!80] (0,0) -- (90:1.8) arc (90:90-\scientistangle:1.8) -- cycle;
    
    % Full Stack (Naranja)
    \pgfmathsetmacro{\startangle}{90-\scientistangle}
    \pgfmathsetmacro{\endangle}{\startangle-\fullstackangle}
    \fill[accentcolor!80] (0,0) -- (\startangle:1.8) arc (\startangle:\endangle:1.8) -- cycle;
    
    % Data Engineer (Verde)
    \pgfmathsetmacro{\startangle}{\endangle}
    \pgfmathsetmacro{\endangle}{\startangle-\dataengineerangle}
    \fill[secondarycolor!40] (0,0) -- (\startangle:1.8) arc (\startangle:\endangle:1.8) -- cycle;
    
    % Círculo blanco interior para efecto donut
    \fill[white] (0,0) circle (1);
    
    % Borde del gráfico
    \draw[line width=1pt, darkgray] (0,0) circle (1.8);
    \draw[line width=1pt, darkgray] (0,0) circle (1);
    
    % Etiquetas
    \node[font=\small\bfseries, color=secondarycolor] at (0,0) {Perfil};
    
\end{tikzpicture}
\end{center}

\vspace{0.3em}

% Leyenda
{\small
\begin{tabular}{@{}cl@{}}
    \tikz\fill[primarycolor!80] (0,0) rectangle (0.3,0.2); & 
    \textbf{Científico} """ + str(scientist) + r"""\% \\[0.2em]
    
    \tikz\fill[accentcolor!80] (0,0) rectangle (0.3,0.2); & 
    \textbf{Full Stack} """ + str(fullstack) + r"""\% \\[0.2em]
    
    \tikz\fill[secondarycolor!40] (0,0) rectangle (0.3,0.2); & 
    \textbf{Data/IA} """ + str(data_engineer) + r"""\% \\
\end{tabular}
}

\end{minipage}
\hfill
\begin{minipage}[t]{0.48\textwidth}
\subsection*{Proyectos Estrella}
\vspace{0.3em}

"""
        
        # Añadir proyectos estrella
        if star_projects:
            for project in star_projects:
                name = self.escape_latex(project.get('name', ''))
                description = self.escape_latex(project.get('description', ''))
                icon = project.get('icon', '\\textbullet')
                
                latex += f"\\noindent\\textcolor{{primarycolor}}{{\\textbf{{{icon}}}}} "
                latex += f"\\textbf{{{name}}}\\\\\n"
                latex += f"{{\\small\\color{{darkgray}} {description}}}\n\n"
                latex += "\\vspace{0.3em}\n\n"
        else:
            # Proyectos por defecto si no hay datos
            latex += r"""
\noindent\textcolor{primarycolor}{\textbf{$\star$}} \textbf{DyCon Toolbox}\\
{\small\color{darkgray} Framework de control óptimo para EDPs}

\vspace{0.3em}

\noindent\textcolor{primarycolor}{\textbf{$\star$}} \textbf{HortiMED}\\
{\small\color{darkgray} Plataforma de simulación agrícola}

\vspace{0.3em}

\noindent\textcolor{primarycolor}{\textbf{$\star$}} \textbf{AGRO-SOFC}\\
{\small\color{darkgray} Modelado de celdas de combustible}

"""
        
        latex += r"""
\end{minipage}

\vspace{0.5em}

"""
        
        return latex
