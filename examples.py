# Ejemplo de uso del generador de CV

from cv_generator import CVGenerator
from cv_generator.sections import (
    PersonalInfoSection,
    ExperienceSection,
    EducationSection,
    SkillsSection,
    PublicationsSection,
    ProjectsSection
)

# Ejemplo 1: Uso básico con todas las secciones
def ejemplo_basico():
    """CV completo con todas las secciones"""
    generator = CVGenerator.from_json_file('data.json')
    generator.build_default_cv()
    generator.save('CVs/cv_completo.tex')
    print("✓ CV completo generado")


# Ejemplo 2: CV personalizado con secciones específicas
def ejemplo_personalizado():
    """CV solo con experiencia y educación"""
    generator = CVGenerator.from_json_file('data.json')
    
    generator.add_section(PersonalInfoSection)
    generator.add_section(ExperienceSection)
    generator.add_section(EducationSection)
    
    generator.save('CVs/cv_breve.tex')
    print("✓ CV breve generado")


# Ejemplo 3: CV técnico
def ejemplo_tecnico():
    """CV enfocado en habilidades técnicas"""
    generator = CVGenerator.from_json_file('data.json')
    
    generator.add_section(PersonalInfoSection)
    generator.add_section(SkillsSection)
    generator.add_section(ExperienceSection)
    generator.add_section(ProjectsSection)
    
    generator.save('CVs/cv_tecnico.tex')
    print("✓ CV técnico generado")


# Ejemplo 4: CV académico
def ejemplo_academico():
    """CV enfocado en educación y publicaciones"""
    generator = CVGenerator.from_json_file('data.json')
    
    generator.add_section(PersonalInfoSection)
    generator.add_section(EducationSection)
    generator.add_section(PublicationsSection)
    generator.add_section(ExperienceSection)
    
    generator.save('CVs/cv_academico.tex')
    print("✓ CV académico generado")


if __name__ == '__main__':
    print("Generando ejemplos de CVs...\n")
    
    ejemplo_basico()
    ejemplo_personalizado()
    ejemplo_tecnico()
    ejemplo_academico()
    
    print("\n✓ Todos los ejemplos generados en CVs/")
    print("\nPara compilar a PDF:")
    print("  cd CVs")
    print("  pdflatex cv_completo.tex")
    print("  pdflatex cv_breve.tex")
    print("  pdflatex cv_tecnico.tex")
    print("  pdflatex cv_academico.tex")
