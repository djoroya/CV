"""
Sección de habilidades
"""

from typing import Dict, Any
from ..base_section import BaseSection


class SkillsSection(BaseSection):
    """Sección de habilidades del CV"""
    
    def render(self) -> str:
        """Renderiza las habilidades como nube de tags con colores por categoría"""
        skills = self.data.get('skills', {})
        
        latex = """
\\section*{\\faLaptopCode\\ Habilidades Técnicas}

\\vspace{0.3em}

"""
        
        # Definir colores para cada categoría
        skill_categories = {
            'programming_languages': ('blue', [68, 114, 196]),      # Azul
            'data_and_ai': ('purple', [112, 48, 160]),              # Morado
            'simulation_and_modeling': ('teal', [0, 176, 176]),     # Verde azulado
            'backend_frontend': ('orange', [230, 126, 34]),         # Naranja
            'devops_and_infrastructure': ('green', [76, 175, 80]),  # Verde
            'engineering_tools': ('red', [220, 57, 18])             # Rojo
        }
        
        # Recolectar todas las habilidades con su color
        all_skills_with_color = []
        
        for key, (color_name, rgb) in skill_categories.items():
            skill_list = skills.get(key, [])
            for skill in skill_list:
                all_skills_with_color.append((skill, color_name))
        
        # Crear nube de tags con colores
        if all_skills_with_color:
            latex += "\\begin{center}\n"
            latex += "\\begin{minipage}{0.95\\textwidth}\n"
            latex += "\\centering\n"
            
            skill_tags = []
            for skill, color in all_skills_with_color:
                escaped = self.escape_latex(skill)
                # Usar un tag con color específico
                skill_tags.append(f"\\skilltagcolor{{{color}}}{{{escaped}}}")
            
            # Unir todos los tags con espacios
            latex += " ".join(skill_tags)
            
            latex += "\n\\end{minipage}\n"
            latex += "\\end{center}\n\n"
            latex += "\\vspace{0.5em}\n\n"
        
        return latex
