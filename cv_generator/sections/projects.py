"""
Sección de proyectos
"""

from typing import Dict, Any
from ..base_section import BaseSection


class ProjectsSection(BaseSection):
    """Sección de proyectos del CV"""
    
    def render(self) -> str:
        """Renderiza los proyectos"""
        projects = self.data.get('projects', [])
        repositories = self.data.get('repositories_and_links', [])
        
        if not projects and not repositories:
            return ""
        
        latex = """
\\section*{\\faProjectDiagram\\ Proyectos y Repositorios}

"""
        
        if projects:
            latex += "\\subsection*{\\textcolor{primarycolor}{Proyectos Destacados}}\n"
            latex += "\\vspace{0.2em}\n"
            project_tags = []
            for p in projects:
                escaped = self.escape_latex(p)
                project_tags.append(f"\\techtag{{{escaped}}}")
            
            latex += " ".join(project_tags)
            latex += "\n\n\\vspace{0.5em}\n\n"
        
        if repositories:
            latex += "\\subsection*{\\textcolor{primarycolor}{\\faGithub\\ Repositorios}}\n"
            latex += "\\begin{itemize}[leftmargin=1.5em]\n"
            for repo in repositories:
                # Extraer el nombre del repo de la URL
                repo_name = repo.split('/')[-1] if '/' in repo else repo
                latex += f"    \\item \\href{{{repo}}}{{\\textcolor{{primarycolor}}{{{repo_name}}}}} \\\\\n"
                latex += f"          {{\\small\\textcolor{{darkgray}}{{{repo}}}}}\n"
            latex += "\\end{itemize}\n\n"
        
        return latex
