import sympy as sp
from latexfuncts import export_latex

def truss_matriz_rigidez_local(coef_rigidez, area, longitud):             # Calcula la matriz de rigidez local para cada elemento
    matriz = (coef_rigidez * area / longitud)* sp.Matrix([
        [1, -1], 
        [-1, 1]
    ])
    return matriz

def truss_sub_matriz_principal(arg_rot, coef_rigidez, area, longitud):    # Calcula la submatriz de rigidez para cada elemento en coordenadas globales
    matriz = (coef_rigidez * area / longitud) * sp.Matrix([
        [sp.cos(arg_rot) * sp.cos(arg_rot), sp.cos(arg_rot) * sp.sin(arg_rot)],
        [sp.cos(arg_rot) * sp.sin(arg_rot), sp.sin(arg_rot) * sp.sin(arg_rot)]
    ])
    return matriz
'''
def sub_matriz_principal_eval(arg_rot, coef_rigidez, area, longitud):    # Calcula la submatriz de rigidez para cada elemento en coordenadas globales
    matriz = (coef_rigidez * area / longitud) * sp.Matrix([
        [(sp.cos(arg_rot).evalf(4)) * (sp.cos(arg_rot).evalf(4)), (sp.cos(arg_rot).evalf(4)) * (sp.sin(arg_rot).evalf(4))],
        [(sp.cos(arg_rot).evalf(4)) * (sp.sin(arg_rot).evalf(4)), (sp.sin(arg_rot).evalf(4)) * (sp.sin(arg_rot).evalf(4))]
    ])
    return matriz
'''
def truss_matriz_rigidez_global_elemento(matriz_prin, matriz_sec):        # Ensambla la matriz de rigidez global de cada elemento
    matriz_rigidez = sp.BlockMatrix([
        [matriz_prin, matriz_sec], 
        [matriz_sec, matriz_prin]
    ])
    return matriz_rigidez

def truss_matriz_rigidez_global(pos11, pos12, pos13, pos14, pos22, pos23, pos24, pos33, pos34, pos44):       # Ensambla la matriz global de todo el sistema
    matriz_rigidez_global = sp.BlockMatrix([
        [pos11, pos12, pos13, pos14],
        [pos12, pos22, pos23, pos24],
        [pos13, pos23, pos33, pos34],
        [pos14, pos24, pos34, pos44]
    ])
    return matriz_rigidez_global

def beam_matriz_rigidez_local_elemento(mod_elas, inercia, long):
    matriz_rigidez_local_elemento = (mod_elas * inercia / (long*long*long)) * sp.Matrix([
        [12, -6*long, -12, -6*long], 
        [-6*long, 4*long*long, 6*long, 2*long*long],
        [-12, 6*long, 12, 6*long],
        [-6*long, 2*long*long, 6*long, 4*long*long]
    ])
    return matriz_rigidez_local_elemento

def beam_sub_matriz_principal1(mod_elas, inercia, long):
    sub_matriz_principal1 = (mod_elas * inercia / (long*long*long)) * sp.Matrix([
        [12, -6*long], 
        [-6*long, 4*long*long]
    ])
    return sub_matriz_principal1

def beam_sub_matriz_principal2(mod_elas, inercia, long):
    sub_matriz_principal2 = (mod_elas * inercia / (long*long*long)) * sp.Matrix([
        [12, 6*long], 
        [6*long, 4*long*long]
    ])
    return sub_matriz_principal2

def beam_sub_matriz_secundaria(mod_elas, inercia, long):
    sub_matriz_principal2 = (mod_elas * inercia / (long*long*long)) * sp.Matrix([
        [-12, -6*long], 
        [6*long, 2*long*long]
    ])
    return sub_matriz_principal2




# Llamada a la función

alpha1 = sp.symbols(r"\alpha_{\text{I}}")



A_11 = truss_sub_matriz_principal(alpha1, 3, 2, 8)
A_12 = -1 * A_11

matriz_de_rigidez = truss_matriz_rigidez_global_elemento(A_11, A_12)

valor = True

matrixinv = matriz_de_rigidez.inv()

sp.init_printing()

export_latex(matrixinv, "/home/axel/FEMpract1/report/sections/sec1_results", "B", mat_no_brackets=True)
