#!/usr/bin/env python3
"""
Script principal para generar CV desde datos JSON
"""

import argparse
import subprocess
import sys
from pathlib import Path

from cv_generator import CVGenerator


def compile_latex(tex_file: str, output_dir: str = None):
    """
    Compila un archivo LaTeX a PDF usando pdflatex
    
    Args:
        tex_file: Ruta al archivo .tex
        output_dir: Directorio de salida para el PDF
    """
    tex_path = Path(tex_file)
    
    if not tex_path.exists():
        print(f"❌ Error: El archivo {tex_file} no existe")
        return False
    
    # Preparar comando
    cmd = ['pdflatex', '-interaction=nonstopmode']
    
    if output_dir:
        cmd.extend(['-output-directory', output_dir])
    
    cmd.append(str(tex_path))
    
    print(f"🔨 Compilando {tex_file}...")
    
    try:
        # Ejecutar pdflatex dos veces para resolver referencias
        for i in range(2):
            result = subprocess.run(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                cwd=tex_path.parent
            )
            
            if result.returncode != 0:
                print(f"❌ Error al compilar LaTeX:")
                print(result.stderr.decode('utf-8'))
                return False
        
        pdf_file = tex_path.with_suffix('.pdf')
        print(f"✓ PDF generado: {pdf_file}")
        return True
        
    except FileNotFoundError:
        print("❌ Error: pdflatex no está instalado")
        print("   Instálalo con: sudo apt-get install texlive-latex-base texlive-lang-spanish")
        return False


def main():
    """Función principal"""
    parser = argparse.ArgumentParser(
        description='Genera un CV en LaTeX desde datos JSON'
    )
    
    parser.add_argument(
        'input',
        help='Archivo JSON con los datos del CV'
    )
    
    parser.add_argument(
        '-o', '--output',
        default='CVs/cv.tex',
        help='Archivo de salida .tex (default: CVs/cv.tex)'
    )
    
    parser.add_argument(
        '-t', '--template',
        help='Ruta a un template LaTeX personalizado'
    )
    
    parser.add_argument(
        '-c', '--compile',
        action='store_true',
        help='Compilar el .tex a PDF automáticamente'
    )
    
    parser.add_argument(
        '--sections',
        nargs='+',
        choices=['personal', 'experience', 'education', 'skills', 'publications', 'projects'],
        help='Secciones específicas a incluir (default: todas)'
    )
    
    args = parser.parse_args()
    
    # Crear generador
    try:
        generator = CVGenerator.from_json_file(args.input, args.template)
        
        # Añadir secciones
        if args.sections:
            from cv_generator.sections import (
                PersonalInfoSection, ExperienceSection, EducationSection,
                SkillsSection, PublicationsSection, ProjectsSection
            )
            
            section_map = {
                'personal': PersonalInfoSection,
                'experience': ExperienceSection,
                'education': EducationSection,
                'skills': SkillsSection,
                'publications': PublicationsSection,
                'projects': ProjectsSection
            }
            
            for section_name in args.sections:
                generator.add_section(section_map[section_name])
        else:
            # Usar todas las secciones por defecto
            generator.build_default_cv()
        
        # Guardar el archivo .tex
        generator.save(args.output)
        
        # Compilar si se solicita
        if args.compile:
            output_dir = str(Path(args.output).parent)
            compile_latex(args.output, output_dir)
        else:
            print(f"\n💡 Para compilar a PDF ejecuta:")
            print(f"   pdflatex {args.output}")
        
    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
