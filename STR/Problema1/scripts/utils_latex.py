from sympy import latex, Eq
from pathlib import Path

def write_equation(symbol, value, filename, description=None):
    """Escribe una ecuación simple en formato LaTeX."""
    content = ""
    if description:
        content += f"% {description}\n"
    content += f"\\begin{{equation}}\n{latex(Eq(symbol, value))}\n\\end{{equation}}\n"
    Path(filename).write_text(content)

def write_text(content, filename):
    """Escribe texto en un archivo .tex."""
    Path(filename).write_text(content)

def write_table(df, filename, caption=None):
    """Exporta un DataFrame a tabla LaTeX."""
    latex_str = df.to_latex(index=False, caption=caption, label=None, escape=False)
    Path(filename).write_text(latex_str)
