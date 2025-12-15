"""
Sección de educación
"""

from typing import Dict, Any
from ..base_section import BaseSection


class EducationSection(BaseSection):
    """Sección de educación del CV"""
    
    def render(self) -> str:
        """Renderiza la educación"""
        education = self.data.get('education', [])
        
        latex = """
\\section*{\\faGraduationCap\\ Educación}

"""
        
        for edu in education:
            degree = self.escape_latex(edu.get('degree', ''))
            institution = self.escape_latex(edu.get('institution', ''))
            location = self.escape_latex(edu.get('location', ''))
            start_year = edu.get('start_year', '')
            end_year = edu.get('end_year', '')
            
            # Iniciar caja de educación
            latex += "\\begin{experiencebox}\n"
            
            latex += f"""\\subsection*{{\\textcolor{{primarycolor}}{{{degree}}}}}
{{\\bfseries {institution}}} \\textcolor{{darkgray}}{{\\faMapMarker\\ {location}}} \\hfill {{\\color{{accentcolor}}\\textit{{{start_year} -- {end_year}}}}}

"""
            
            # Áreas de enfoque
            focus = edu.get('focus', [])
            if focus:
                latex += "\\vspace{0.2em}\n"
                latex += "\\textcolor{darkgray}{\\textbf{Especialización:}}\n"
                latex += "\\begin{itemize}[leftmargin=1em]\n"
                for area in focus:
                    latex += f"    \\item {self.escape_latex(area)}\n"
                latex += "\\end{itemize}\n"
            
            # Cerrar caja de educación
            latex += "\\end{experiencebox}\n\n"
        
        return latex
