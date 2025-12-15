"""
Sección de habilidades
"""

from typing import Dict, Any
from ..base_section import BaseSection


class SkillsSection(BaseSection):
    """Sección de habilidades del CV"""
    
    def render(self) -> str:
        """Renderiza las habilidades"""
        skills = self.data.get('skills', {})
        
        latex = """
\\section*{\\faLaptopCode\\ Habilidades Técnicas}

"""
        
        skill_categories = {
            'programming_languages': ('Lenguajes de Programación', '\\faCode'),
            'data_and_ai': ('Data Science e Inteligencia Artificial', '\\faBrain'),
            'simulation_and_modeling': ('Simulación y Modelado', '\\faCube'),
            'backend_frontend': ('Desarrollo Backend/Frontend', '\\faServer'),
            'devops_and_infrastructure': ('DevOps e Infraestructura', '\\faDocker'),
            'engineering_tools': ('Herramientas de Ingeniería', '\\faCogs')
        }
        
        for key, (title, icon) in skill_categories.items():
            skill_list = skills.get(key, [])
            if skill_list:
                latex += f"\\subsection*{{\\textcolor{{primarycolor}}{{{icon}\\ {title}}}}}\n"
                
                # Crear tags visuales para las habilidades
                latex += "\\vspace{0.2em}\n"
                skill_tags = []
                for s in skill_list:
                    escaped = self.escape_latex(s)
                    skill_tags.append(f"\\techtag{{{escaped}}}")
                
                latex += " ".join(skill_tags)
                latex += "\n\n\\vspace{0.5em}\n\n"
        
        return latex
