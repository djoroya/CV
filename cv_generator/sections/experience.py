"""
Sección de experiencia laboral
"""

from typing import Dict, Any
from ..base_section import BaseSection


class ExperienceSection(BaseSection):
    """Sección de experiencia laboral del CV"""
    
    def render(self) -> str:
        """Renderiza la experiencia laboral"""
        experiences = self.data.get('work_experience', [])
        
        latex = """
\\section*{\\faBriefcase\\ Experiencia Profesional}

"""
        
        for exp in experiences:
            role = self.escape_latex(exp.get('role', ''))
            company = self.escape_latex(exp.get('company', ''))
            location = self.escape_latex(exp.get('location', ''))
            start_date = exp.get('start_date', '')
            end_date = exp.get('end_date', 'Present')
            
            # Formato de fecha
            date_range = f"{start_date} -- {end_date}"
            
            # Iniciar caja de experiencia
            latex += "\\begin{experiencebox}\n"
            
            latex += f"""\\subsection*{{\\textcolor{{primarycolor}}{{{role}}}}}
{{\\bfseries {company}}} \\textcolor{{darkgray}}{{\\faMapMarker\\ {location}}} \\hfill {{\\color{{accentcolor}}\\textit{{{date_range}}}}}

"""
            
            # Tecnologías con estilo de badges
            technologies = exp.get('technologies', [])
            if technologies:
                latex += "\\vspace{0.2em}\n"
                latex += "\\textcolor{darkgray}{\\textbf{Tecnologías:}} \\\\[0.2em]\n"
                tech_tags = []
                for t in technologies:
                    tech_escaped = self.escape_latex(t)
                    tech_tags.append(f"\\techtag{{{tech_escaped}}}")
                latex += " ".join(tech_tags)
                latex += "\n\n"
            
            # Responsabilidades
            responsibilities = exp.get('responsibilities', [])
            if responsibilities:
                latex += "\\vspace{0.2em}\n"
                latex += "\\begin{itemize}[leftmargin=1em]\n"
                for resp in responsibilities:
                    latex += f"    \\item {self.escape_latex(resp)}\n"
                latex += "\\end{itemize}\n"
            
            # Cerrar caja de experiencia
            latex += "\\end{experiencebox}\n\n"
        
        return latex
