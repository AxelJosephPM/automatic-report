import sympy as sp
from sympy.printing.latex import LatexPrinter

class CustomLatexPrinter(LatexPrinter):
    def _print_Function(self, func, **kwargs):
        if func.func == sp.sin:
            return r"s\left(%s\right)" % self._print(func.args[0])
        elif func.func == sp.cos:
            return r"c\left(%s\right)" % self._print(func.args[0])
        return super()._print_Function(func, **kwargs)

def custom_latex(expression, directory, filename, mat_no_brackets = False):
    #latex_code = CustomLatexPrinter().doprint(expression)
    printer = CustomLatexPrinter()
    
    if mat_no_brackets == True:
        latex_code = printer.doprint(expression)
        latex_code = latex_code.replace(r'\left[', r'\begin{matrix}').replace(r'\right]', r'\end{matrix}')
    else:
        latex_code = CustomLatexPrinter().doprint(expression)


    file_path = f"{directory}/{filename}.tex"
    
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(latex_code)
    
    print(f"Archivo guardado en: {file_path}")

def export_latex(expression, directory, filename, mat_no_brackets = False):
    """
    Exporta la representación en formato LaTeX de una expresión de SymPy a un archivo .tex.

    Parámetros:
        expression (sympy.Expr): Expresión de SymPy a convertir en LaTeX.
        directory (str): Directorio donde se guardará el archivo.
        filename (str): Nombre del archivo sin extensión.
        mat_no_brackets (bool): Indica si la matriz llava o no parentesis, para matrices acopladas.
    """
    if mat_no_brackets == True:
        latex_code = sp.latex(expression, mode='plain')  # 'mode=plain' evita \left y \right
        latex_code = latex_code.replace(r'\left[', r'\begin{matrix}').replace(r'\right]', r'\end{matrix}')
    else:
        latex_code = sp.latex(expression)

    file_path = f"{directory}/{filename}.tex"
    
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(latex_code)
    
    print(f"Archivo guardado en: {file_path}")

# Ejemplo de uso:
#x, y = sp.symbols('x y')
#expr = sp.sin(x) + sp.exp(y)
#export_latex(expr, "./", "output")