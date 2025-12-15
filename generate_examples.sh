#!/bin/bash
# Script de ejemplo para generar diferentes versiones del CV

echo "🚀 Generador de CV - Ejemplos"
echo "=============================="
echo ""

PYTHON="/home/djoroya/projects/research/cc/.conda/bin/python"

# Crear carpeta CVs si no existe
mkdir -p CVs

# CV completo
echo "1. Generando CV completo..."
$PYTHON generate_cv.py data.json -o CVs/cv_completo.tex --compile
echo ""

# CV breve (solo personal, experiencia y educación)
echo "2. Generando CV breve..."
$PYTHON generate_cv.py data.json -o CVs/cv_breve.tex --sections personal experience education
echo ""

# CV técnico (con habilidades y proyectos)
echo "3. Generando CV técnico..."
$PYTHON generate_cv.py data.json -o CVs/cv_tecnico.tex --sections personal skills experience projects
echo ""

# CV académico (con educación y publicaciones)
echo "4. Generando CV académico..."
$PYTHON generate_cv.py data.json -o CVs/cv_academico.tex --sections personal education publications experience
echo ""

echo "✓ Todos los CVs generados en la carpeta CVs/"
echo ""
echo "Para compilar manualmente:"
echo "  cd CVs"
echo "  pdflatex cv_breve.tex"
echo "  pdflatex cv_tecnico.tex"
echo "  pdflatex cv_academico.tex"
