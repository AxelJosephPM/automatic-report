import sympy as sp
import numpy
#import latexfuncts as lf
#from latexfuncts import export_latex 
from latexfuncts import export_latex

#from source.latexfuncts.py import export_latex

# Definir los símbolos
E, A1, L, a, F0 = sp.symbols('E A1 L a F0')
u2, u3, u4, u5 = sp.symbols('u2 u3 u4 u5')

# Definir la matriz de coeficientes
K = (E * A1 / (2 * L)) * sp.Matrix([
    [12 + 4*a, -(5 + 3*a), 0, 0],
    [-(5 + 3*a), 8 + 8*a, -(3 + 5*a), 0],
    [0, -(3 + 5*a), 4 + 12*a, -(1 + 7*a)],
    [0, 0, -(1 + 7*a), 1 + 7*a]
])

# Definir el vector de incógnitas y el vector de términos independientes
U = sp.Matrix([u2, u3, u4, u5])
F = sp.Matrix([0, 0, 0, F0])

# Calcular la inversa de la matriz de coeficientes
K_inv = K.inv()

# Resolver el sistema
U_sol = K_inv * F

# Imprimir en formato LaTeX
#print("Matriz de coeficientes (K):")
#print(sp.latex(K))
#print("\nInversa de K:")
#print(sp.latex(K_inv))
#print("\nSolución del sistema:")
#print(sp.latex(U_sol))

atan = numpy.atan2(1,4) * 180/numpy.pi
print(atan)


#export_latex(K_inv, "/home/axel/FEMpract1/report/sections/sec1_results", "k_inversa")