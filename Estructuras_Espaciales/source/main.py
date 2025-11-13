import sympy as sp
import latexfuncts
from symbfuncts import truss_matriz_rigidez_local, truss_sub_matriz_principal, truss_matriz_rigidez_global_elemento, truss_sub_matriz_principal, truss_matriz_rigidez_global

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#   Definimos las constantes de cada elemento (Coeficiente de rigidez, Area y Longitud)
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# Coef. de rigidez
mod_elas1 = sp.symbols(r"E_{\text{I}}")
mod_elas2 = sp.symbols(r"E_{\text{II}}")
mod_elas3 = sp.symbols(r"E_{\text{III}}")
mod_elas4 = sp.symbols(r"E_{\text{IV}}")
mod_elas5 = sp.symbols(r"E_{\text{V}}")
mod_elas6 = sp.symbols(r"E_{\text{VI}}")

# Area
Area1 = sp.symbols(r"A_{\text{I}}")
Area2 = sp.symbols(r"A_{\text{II}}")
Area3 = sp.symbols(r"A_{\text{III}}")
Area4 = sp.symbols(r"A_{\text{IV}}")
Area5 = sp.symbols(r"A_{\text{V}}")
Area6 = sp.symbols(r"A_{\text{VI}}")

# Longitud
Long1 = sp.symbols(r"L_{\text{I}}")
Long2 = sp.symbols(r"L_{\text{II}}")
Long3 = sp.symbols(r"L_{\text{III}}")
Long4 = sp.symbols(r"L_{\text{IV}}")
Long5 = sp.symbols(r"L_{\text{V}}")
Long6 = sp.symbols(r"L_{\text{VI}}")

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#   Definimos las matrices de rigidez locales de cada elemento
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

mat_rig_local1 = truss_matriz_rigidez_local(mod_elas1, Area1, Long1)
mat_rig_local2 = truss_matriz_rigidez_local(mod_elas2, Area2, Long2)
mat_rig_local3 = truss_matriz_rigidez_local(mod_elas3, Area3, Long3)
mat_rig_local4 = truss_matriz_rigidez_local(mod_elas4, Area4, Long4)
mat_rig_local5 = truss_matriz_rigidez_local(mod_elas5, Area5, Long5)
mat_rig_local6 = truss_matriz_rigidez_local(mod_elas6, Area6, Long6)

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#   Definimos las matrices de rigidez globales de cada elemento
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# Definimos los angulos de rotacion del sistema de referencia de cada elemento
angulo1 = sp.symbols(r"\alpha_{\text{I}}")
angulo2 = sp.symbols(r"\alpha_{\text{II}}")
angulo3 = sp.symbols(r"\alpha_{\text{III}}")
angulo4 = sp.symbols(r"\alpha_{\text{IV}}")
angulo5 = sp.symbols(r"\alpha_{\text{V}}")
angulo6 = sp.symbols(r"\alpha_{\text{VI}}")

# Definimos las submatrices principales de la matriz de rigidez global de cada elemento
a11_elemento1 = truss_sub_matriz_principal(angulo1, mod_elas1, Area1, Long1)
a12_elemento1 = -1 * a11_elemento1
#a22_elemento1 = a11_elemento1

a11_elemento2 = truss_sub_matriz_principal(angulo2, mod_elas2, Area2, Long2)
a12_elemento2 = -1 * a11_elemento2
#a22_elemento2 = a11_elemento2

a11_elemento3 = truss_sub_matriz_principal(angulo3, mod_elas3, Area3, Long3)
a12_elemento3 = -1 * a11_elemento3
#a22_elemento3 = a11_elemento3

a11_elemento4 = truss_sub_matriz_principal(angulo4, mod_elas4, Area4, Long4)
a12_elemento4 = -1 * a11_elemento4
#a22_elemento4 = a11_elemento4

a11_elemento5 = truss_sub_matriz_principal(angulo5, mod_elas5, Area5, Long5)
a12_elemento5 = -1 * a11_elemento5
#a22_elemento5 = a11_elemento5

a11_elemento6 = truss_sub_matriz_principal(angulo6, mod_elas6, Area6, Long6)
a12_elemento6 = -1 * a11_elemento6
#a22_elemento5 = a11_elemento5

# Ensamblamos la matriz de rigidez global de cada elemento
mat_rig_global1 = truss_matriz_rigidez_global_elemento(a11_elemento1, a12_elemento1)
mat_rig_global2 = truss_matriz_rigidez_global_elemento(a11_elemento2, a12_elemento2)
mat_rig_global3 = truss_matriz_rigidez_global_elemento(a11_elemento3, a12_elemento3)
mat_rig_global4 = truss_matriz_rigidez_global_elemento(a11_elemento4, a12_elemento4)
mat_rig_global5 = truss_matriz_rigidez_global_elemento(a11_elemento5, a12_elemento5)
mat_rig_global6 = truss_matriz_rigidez_global_elemento(a11_elemento6, a12_elemento6)

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#   Definimos la matriz global del sistema
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

matriz_rig_global_sis = truss_matriz_rigidez_global(
    a11_elemento1 + a11_elemento4, a12_elemento1, a12_elemento4, sp.Matrix.zeros(2, 2), 
    a11_elemento1 + a11_elemento2 + a11_elemento5, a12_elemento5, a12_elemento2,
    a11_elemento1 + a11_elemento2 + a11_elemento3 + a11_elemento4, a12_elemento4,
    a11_elemento2 + a11_elemento3 + a11_elemento4)


matriz_rig_global_sis2 = truss_matriz_rigidez_global(
    a11_elemento1 + a11_elemento4 + a11_elemento6, a12_elemento1, a12_elemento4, a12_elemento6, 
    a11_elemento1 + a11_elemento2 + a11_elemento5, a12_elemento5, a12_elemento2,
    a11_elemento1 + a11_elemento2 + a11_elemento3 + a11_elemento4, a12_elemento4,
    a11_elemento2 + a11_elemento3 + a11_elemento4 + a11_elemento6)
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#   Definimos los valores de las variables
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# Definir variables simbólicas
E, A, L = sp.symbols('E A L')

f_nodo = sp.symbols(r'F')

# Coef. de rigidez
mod_elas1_valor = E
mod_elas2_valor = E
mod_elas3_valor = E
mod_elas4_valor = E
mod_elas5_valor = E
mod_elas6_valor = E

# Area
Area1_valor = A
Area2_valor = A
Area3_valor = A
Area4_valor = A
Area5_valor = A
Area6_valor = A

# Angulos
angulo1_valor = -1 * sp.atan2(1,4)
angulo2_valor = (-1 * sp.pi/2)
angulo3_valor = (sp.atan2(1,4))
angulo4_valor = (-1 * sp.pi/2)
angulo5_valor = (sp.atan2(3,4))
angulo6_valor = (-1 * (sp.atan2(3,4)))


# Longitud
Long1_valor = L * sp.sqrt(1 + 1 / 16)
Long2_valor = L / 2
Long3_valor = L * sp.sqrt(1 + 1 / 16)
Long4_valor = L
Long5_valor = L * sp.sqrt(1 + 1 / 16 + 1/4)
Long6_valor = L * sp.sqrt(1 + 1 / 16 + 1/4)

num_dni = [0,9,7,6,8,7] # Reemplaza 123456 con tu número de DNI 

if (0 <= num_dni[0] <= 4):
    Area3_valor= 2 * A
if (0 <= num_dni[1] <= 4):
    mod_elas3_valor= 2 * E 
if (0 <= num_dni[2] <= 4):
    Area5_valor= 0.5 * A
if (0 <= num_dni[3] <= 4):
    mod_elas5_valor= 0.5 * E 
if (0 <= num_dni[4] <= 4):
    f_nodo= 2 * f_nodo
if (0 <= num_dni[5] <= 4):
    f_nodo= 3 * f_nodo
'''
for i in num_dni : 
    # Aplicar variaciones según el DNI
    Area3_valor= 2 * A if 0 <= num_dni[0] <= 4 else A,
    mod_elas3_valor= 2 * E if 0 <= num_dni[1] <= 4 else E,
    Area5_valor= 0.5 * A if 0 <= num_dni[2] <= 4 else A,
    mod_elas5_valor= 0.5 * E if 0 <= num_dni[3] <= 4 else E,
    f_nodo= 2 * F if 0 <= num_dni[4] <= 4 else F,
    f_nodo= 3 * F if 0 <= num_dni[5] <= 4 else F
'''
fuerza_y = (f_nodo * -1 * 0.97)
fuerza_x = (f_nodo * 0.242)

#fuerza_x_eval = fuerza_x.subs(modificaciones)
#fuerza_y_eval = fuerza_y.subs(modificaciones)

# Definimos los valores a evaluar
valores_rig_local1 = {mod_elas1: mod_elas1_valor, Area1: Area1_valor, Long1: Long1_valor}
valores_rig_local2 = {mod_elas2: mod_elas2_valor, Area2: Area2_valor, Long2: Long2_valor}
valores_rig_local3 = {mod_elas3: mod_elas3_valor, Area3: Area3_valor, Long3: Long3_valor}
valores_rig_local4 = {mod_elas4: mod_elas4_valor, Area4: Area4_valor, Long4: Long4_valor}
valores_rig_local5 = {mod_elas5: mod_elas5_valor, Area5: Area5_valor, Long5: Long5_valor}
valores_rig_local6 = {mod_elas6: mod_elas6_valor, Area6: Area6_valor, Long6: Long6_valor}

valores_a11_elemento1 = {mod_elas1: mod_elas1_valor, Area1: Area1_valor, Long1: Long1_valor, angulo1: angulo1_valor}
valores_a11_elemento2 = {mod_elas2: mod_elas2_valor, Area2: Area2_valor, Long2: Long2_valor, angulo2: angulo2_valor}
valores_a11_elemento3 = {mod_elas3: mod_elas3_valor, Area3: Area3_valor, Long3: Long3_valor, angulo3: angulo3_valor}
valores_a11_elemento4 = {mod_elas4: mod_elas4_valor, Area4: Area4_valor, Long4: Long4_valor, angulo4: angulo4_valor}
valores_a11_elemento5 = {mod_elas5: mod_elas5_valor, Area5: Area5_valor, Long5: Long5_valor, angulo5: angulo5_valor}
valores_a11_elemento6 = {mod_elas6: mod_elas6_valor, Area6: Area6_valor, Long6: Long6_valor, angulo6: angulo6_valor}

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#   Actualizamos las variables y redondeamos los decimales de todas las matrices
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Num_dec_redon = 3   # Numero de decimales que queremos 

mat_rig_local1_eval = sp.N(mat_rig_local1.subs(valores_rig_local1), Num_dec_redon)
mat_rig_local2_eval = sp.N(mat_rig_local2.subs(valores_rig_local2), Num_dec_redon)
mat_rig_local3_eval = sp.N(mat_rig_local3.subs(valores_rig_local3), Num_dec_redon)
mat_rig_local4_eval = sp.N(mat_rig_local4.subs(valores_rig_local4), Num_dec_redon)
mat_rig_local5_eval = sp.N(mat_rig_local5.subs(valores_rig_local5), Num_dec_redon)
mat_rig_local6_eval = sp.N(mat_rig_local6.subs(valores_rig_local6), Num_dec_redon)

a11_elemento1_eval = sp.N(a11_elemento1.subs(valores_a11_elemento1), Num_dec_redon)
a12_elemento1_eval = -1 * a11_elemento1_eval

a11_elemento2_eval = sp.N(a11_elemento2.subs(valores_a11_elemento2), Num_dec_redon)
a12_elemento2_eval = -1 * a11_elemento2_eval

a11_elemento3_eval = sp.N(a11_elemento3.subs(valores_a11_elemento3), Num_dec_redon)
a12_elemento3_eval = -1 * a11_elemento3_eval

a11_elemento4_eval = sp.N(a11_elemento4.subs(valores_a11_elemento4), Num_dec_redon)
a12_elemento4_eval = -1 * a11_elemento4_eval

a11_elemento5_eval = sp.N(a11_elemento5.subs(valores_a11_elemento5), Num_dec_redon)
a12_elemento5_eval = -1 * a11_elemento5_eval

a11_elemento6_eval = sp.N(a11_elemento6.subs(valores_a11_elemento6), Num_dec_redon)
a12_elemento6_eval = -1 * a11_elemento6_eval

mat_rig_global1_eval = truss_matriz_rigidez_global_elemento(a11_elemento1_eval, a12_elemento1_eval)
mat_rig_global2_eval = truss_matriz_rigidez_global_elemento(a11_elemento2_eval, a12_elemento2_eval)
mat_rig_global3_eval = truss_matriz_rigidez_global_elemento(a11_elemento3_eval, a12_elemento3_eval)
mat_rig_global4_eval = truss_matriz_rigidez_global_elemento(a11_elemento4_eval, a12_elemento4_eval)
mat_rig_global5_eval = truss_matriz_rigidez_global_elemento(a11_elemento5_eval, a12_elemento5_eval)
mat_rig_global6_eval = truss_matriz_rigidez_global_elemento(a11_elemento6_eval, a12_elemento6_eval)

# Ensamblamos la matrix de rigidez global del sistema con los nuevos datos
matriz_rig_global_sis_eval = truss_matriz_rigidez_global(
    a11_elemento1_eval + a11_elemento4_eval, a12_elemento1_eval, a12_elemento4_eval, sp.Matrix.zeros(2,2), 
    a11_elemento1_eval + a11_elemento2_eval + a11_elemento5_eval, a12_elemento5_eval, a12_elemento2_eval,
    a11_elemento1_eval + a11_elemento2_eval + a11_elemento3_eval + a11_elemento4_eval, a12_elemento4_eval,
    a11_elemento2_eval + a11_elemento3_eval + a11_elemento4_eval)

matriz_rig_global_sis_eval2 = truss_matriz_rigidez_global(
    a11_elemento1_eval + a11_elemento4_eval + a11_elemento6_eval, a12_elemento1_eval, a12_elemento4_eval, a12_elemento6_eval, 
    a11_elemento1_eval + a11_elemento2_eval + a11_elemento5_eval, a12_elemento5_eval, a12_elemento2_eval,
    a11_elemento1_eval + a11_elemento2_eval + a11_elemento3_eval + a11_elemento4_eval, a12_elemento4_eval,
    a11_elemento2_eval + a11_elemento3_eval + a11_elemento4_eval + a11_elemento6_eval)

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#   Resolvemos el sistema
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

matriz_rig_global_sis_reducido = sp.Matrix([
    [ 1.47*A*E/L,  0.191*A*E/L, -0.419*A*E/L, 0, -2.0*A*E/L],
    [ 0.191*A*E/L, 2.37*A*E/L, -0.314*A*E/L, 0, 0],
    [-0.419*A*E/L, -0.314*A*E/L, 3.17*A*E/L, 0, -A*E/L],
    [ 0, 0, 0, 1.83*A*E/L, 0.457*A*E/L],
    [-2.0*A*E/L, 0, -A*E/L, 0.457*A*E/L, 3.11*A*E/L]
])

matriz_rig_global_sis_reducido2 = sp.Matrix([
    [ 1.47*A*E/L,  0.191*A*E/L, -0.419*A*E/L, -0.314*A*E/L, -2.0*A*E/L],
    [ 0.191*A*E/L,  2.37*A*E/L, -0.419*A*E/L, -0.314*A*E/L,  0        ],
    [-0.419*A*E/L, -0.419*A*E/L,  3.17*A*E/L,  0,           0        ],
    [-0.314*A*E/L, -0.314*A*E/L,  0,           2.38*A*E/L,  0.0375*A*E/L],
    [-2.0*A*E/L,    0,            0,           0.0375*A*E/L, 3.43*A*E/L]
])



vec_fuerzas = sp.Matrix([0, 0, 0, fuerza_x, fuerza_y])

matriz_rig_global_sis_inv = matriz_rig_global_sis_reducido.inv()

desplazamientos = matriz_rig_global_sis_reducido.inv() * vec_fuerzas

matriz_rig_global_sis_inv2 = matriz_rig_global_sis_reducido2.inv()

desplazamientos2 = matriz_rig_global_sis_reducido2.inv() * vec_fuerzas

tensiones = matriz_rig_global_sis_reducido * desplazamientos




#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#   Exportamos los resultados simbolicos a nuetro documento .tex
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

latexfuncts.export_latex(mat_rig_local1, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_local1")
latexfuncts.export_latex(mat_rig_local2, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_local2")
latexfuncts.export_latex(mat_rig_local3, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_local3")
latexfuncts.export_latex(mat_rig_local4, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_local4")
latexfuncts.export_latex(mat_rig_local5, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_local5")
latexfuncts.export_latex(mat_rig_local6, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_local6")

latexfuncts.export_latex(mat_rig_local1_eval, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_local1_eval")
latexfuncts.export_latex(mat_rig_local2_eval, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_local2_eval")
latexfuncts.export_latex(mat_rig_local3_eval, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_local3_eval")
latexfuncts.export_latex(mat_rig_local4_eval, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_local4_eval")
latexfuncts.export_latex(mat_rig_local5_eval, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_local5_eval")
latexfuncts.export_latex(mat_rig_local6_eval, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_local6_eval")

latexfuncts.export_latex(mat_rig_global1, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_global1", mat_no_brackets=True)
latexfuncts.export_latex(mat_rig_global2, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_global2", mat_no_brackets=True)
latexfuncts.export_latex(mat_rig_global3, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_global3", mat_no_brackets=True)
latexfuncts.export_latex(mat_rig_global4, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_global4", mat_no_brackets=True)
latexfuncts.export_latex(mat_rig_global5, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_global5", mat_no_brackets=True)
latexfuncts.export_latex(mat_rig_global6, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_global6", mat_no_brackets=True)

latexfuncts.export_latex(mat_rig_global1_eval, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_global1_eval", mat_no_brackets=True)
latexfuncts.export_latex(mat_rig_global2_eval, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_global2_eval", mat_no_brackets=True)
latexfuncts.export_latex(mat_rig_global3_eval, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_global3_eval", mat_no_brackets=True)
latexfuncts.export_latex(mat_rig_global4_eval, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_global4_eval", mat_no_brackets=True)
latexfuncts.export_latex(mat_rig_global5_eval, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_global5_eval", mat_no_brackets=True)
latexfuncts.export_latex(mat_rig_global6_eval, "/home/axel/FEMpract1/report/sections/sec1_results", "mat_rig_global6_eval", mat_no_brackets=True)

latexfuncts.custom_latex(matriz_rig_global_sis, "/home/axel/FEMpract1/report/sections/sec1_results", "matriz_rig_glob", mat_no_brackets=True)
latexfuncts.custom_latex(matriz_rig_global_sis2, "/home/axel/FEMpract1/report/sections/sec1_results", "matriz_rig_glob2", mat_no_brackets=True)

latexfuncts.export_latex(matriz_rig_global_sis_eval, "/home/axel/FEMpract1/report/sections/sec1_results", "matriz_rig_glob_eval", mat_no_brackets=True)
latexfuncts.export_latex(matriz_rig_global_sis_eval2, "/home/axel/FEMpract1/report/sections/sec1_results", "matriz_rig_glob_eval2", mat_no_brackets=True)

latexfuncts.export_latex(fuerza_x, "/home/axel/FEMpract1/report/sections/sec1_results", "fuerza_x")
latexfuncts.export_latex(fuerza_y, "/home/axel/FEMpract1/report/sections/sec1_results", "fuerza_y")

latexfuncts.export_latex(matriz_rig_global_sis_reducido, "/home/axel/FEMpract1/report/sections/sec1_results", "atriz_rig_global_sis_reducido")
latexfuncts.export_latex(matriz_rig_global_sis_reducido2, "/home/axel/FEMpract1/report/sections/sec1_results", "atriz_rig_global_sis_reducido2")
latexfuncts.export_latex(sp.N(desplazamientos, Num_dec_redon), "/home/axel/FEMpract1/report/sections/sec1_results", "desplazamientos")
latexfuncts.export_latex(sp.N(desplazamientos2, Num_dec_redon), "/home/axel/FEMpract1/report/sections/sec1_results", "desplazamientos2")
latexfuncts.export_latex(sp.N(matriz_rig_global_sis_inv, Num_dec_redon), "/home/axel/FEMpract1/report/sections/sec1_results", "matriz_rig_global_sis_inv")
latexfuncts.export_latex(sp.N(matriz_rig_global_sis_inv2, Num_dec_redon), "/home/axel/FEMpract1/report/sections/sec1_results", "matriz_rig_global_sis_inv2")