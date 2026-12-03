import os
import sys

# Añade la carpeta del proyecto a la ruta de Python para que
# los tests puedan importar los módulos (app, calculadora, etc.)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
