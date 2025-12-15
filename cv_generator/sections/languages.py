"""
Sección de idiomas
"""

from typing import Dict, Any
from ..base_section import BaseSection


class LanguagesSection(BaseSection):
    """Sección de idiomas del CV"""
    
    def render(self) -> str:
        """Renderiza los idiomas"""
        info = self.data.get('personal_info', {})
        languages = info.get('languages', [])
        
        if not languages:
            return ""
        
        latex = """
\\section*{\\faLanguage\\ Idiomas}

\\begin{tabular}{@{}ll@{}}
"""
        
        for lang in languages:
            lang_name = self.escape_latex(lang.get('language', ''))
            level = self.escape_latex(lang.get('level', ''))
            latex += f"    \\textbf{{{lang_name}:}} & {level} \\\\\n"
        
        latex += "\\end{tabular}\n\n"
        
        return latex
