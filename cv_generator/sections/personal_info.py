"""
Sección de información personal
"""

from typing import Dict, Any
from ..base_section import BaseSection


class PersonalInfoSection(BaseSection):
    """Sección de información personal del CV"""
    
    def render(self) -> str:
        """Renderiza la información personal"""
        info = self.data.get('personal_info', {})
        
        # Nombre
        name = self.escape_latex(info.get('full_name', ''))
        
        # Resumen profesional
        prof_summary = self.data.get('professional_summary', {})
        title = self.escape_latex(prof_summary.get('title', ''))
        years_exp = prof_summary.get('years_experience', 0)
        description = self.escape_latex(prof_summary.get('description', ''))
        
        # Dirección
        address = info.get('address', {})
        address_line = f"{address.get('area', '')}, {address.get('province', '')}, {address.get('country', '')}"
        address_line = self.escape_latex(address_line)
        
        # Contacto
        contact = info.get('contact', {})
        phone = self.escape_latex(contact.get('phone', ''))
        email = contact.get('email', '')
        
        # Fecha de nacimiento
        dob = info.get('date_of_birth', '')
        
        latex = f"""
% ============================================
% ENCABEZADO PROFESIONAL
% ============================================

\\begin{{minipage}}[c]{{0.75\\textwidth}}
\\vspace{{0.5cm}}
    {{\\Huge\\color{{primarycolor}}\\textbf{{{name}}}}}
    \\\\[0.3em]
    {{\\Large\\color{{secondarycolor}}{title}}}
    \\\\[0.2em]
    {{\\color{{darkgray}}\\textit{{{years_exp} años de experiencia}}}}
\\end{{minipage}}
\\hfill
\\begin{{minipage}}[c]{{0.20\\textwidth}}
\\begin{{flushright}}
\\begin{{tikzpicture}}
    \\node[circle,
          minimum size=3cm,
          path picture={{
              \\node at (path picture bounding box.center){{
                  \\includegraphics[width=3cm]{{photo.png}}
              }};
          }},
          draw=primarycolor,
          line width=2pt] {{}};
\\end{{tikzpicture}}
\\end{{flushright}}
\\end{{minipage}}

\\vspace{{0.5em}}

% Línea separadora decorativa
{{\\color{{primarycolor}}\\noindent\\rule{{\\textwidth}}{{1pt}}}}

\\vspace{{0.5em}}

% Información de contacto
\\begin{{center}}
\\begin{{tabular}}{{@{{}}c@{{\\hspace{{2em}}}}c@{{\\hspace{{2em}}}}c@{{}}}}
    \\faEnvelope\\ \\href{{mailto:{email}}}{{{email}}} &
    \\faPhone\\ {phone} &
    \\faMapMarker\\ {address_line}
\\end{{tabular}}
\\end{{center}}

\\vspace{{0.5em}}

{{\\color{{primarycolor}}\\noindent\\rule{{\\textwidth}}{{1pt}}}}

\\vspace{{0.3em}}

% Resumen profesional
\\begin{{flushleft}}
{{\\color{{secondarycolor}}\\textit{{{description}}}}}
\\end{{flushleft}}

\\vspace{{0.5em}}

"""
        
        return latex
