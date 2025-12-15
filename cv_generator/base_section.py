"""
Clase base para todas las secciones del CV
"""

from abc import ABC, abstractmethod
from typing import Dict, Any


class BaseSection(ABC):
    """Clase base abstracta para secciones del CV"""
    
    def __init__(self, data: Dict[str, Any]):
        self.data = data
    
    @abstractmethod
    def render(self) -> str:
        """
        Renderiza la sección a código LaTeX
        
        Returns:
            str: Código LaTeX de la sección
        """
        pass
    
    def escape_latex(self, text: str) -> str:
        """
        Escapa caracteres especiales de LaTeX
        
        Args:
            text: Texto a escapar
            
        Returns:
            str: Texto escapado
        """
        if not isinstance(text, str):
            text = str(text)
        
        # Primero escapar la barra invertida
        text = text.replace('\\', r'\textbackslash{}')
        
        # Luego el resto de caracteres especiales
        replacements = {
            '&': r'\&',
            '%': r'\%',
            '$': r'\$',
            '#': r'\#',
            '_': r'\_',
            '{': r'\{',
            '}': r'\}',
            '~': r'\textasciitilde{}',
            '^': r'\^{}',
        }
        
        for old, new in replacements.items():
            text = text.replace(old, new)
        
        return text
