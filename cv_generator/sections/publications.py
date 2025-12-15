"""
Sección de publicaciones
"""

from typing import Dict, Any
from ..base_section import BaseSection


class PublicationsSection(BaseSection):
    """Sección de publicaciones del CV"""
    
    def render(self) -> str:
        """Renderiza las publicaciones"""
        publications = self.data.get('publications', [])
        
        if not publications:
            return ""
        
        latex = """
\\section*{\\faBook\\ Publicaciones}

\\begin{enumerate}[leftmargin=2em]
"""
        
        for pub in publications:
            title = self.escape_latex(pub.get('title', ''))
            journal = pub.get('journal', '')
            year = pub.get('year', '')
            doi = pub.get('doi', '')
            
            latex += f"    \\item "
            
            if journal:
                journal = self.escape_latex(journal)
                latex += f"\\textbf{{\\textcolor{{secondarycolor}}{{{title}}}}}.\\\\[0.2em]\n          "
                latex += f"{{\\textit{{{journal}}}}}, \\textcolor{{accentcolor}}{{{year}}}."
            else:
                latex += f"\\textbf{{\\textcolor{{secondarycolor}}{{{title}}}}}.\\\\[0.2em]\n          "
                latex += f"\\textcolor{{accentcolor}}{{{year}}}."
            
            if doi:
                doi_escaped = self.escape_latex(doi)
                latex += f"\\\\[0.1em]\n          \\textcolor{{darkgray}}{{DOI:}} \\href{{https://doi.org/{doi}}}{{\\textcolor{{primarycolor}}{{{doi_escaped}}}}}"
            
            latex += "\\\\[0.5em]\n"
        
        latex += "\\end{enumerate}\n\n"
        
        return latex
