import sympy as sp
import latexfuncts
from symbfuncts import beam_matriz_rigidez_local_elemento, beam_sub_matriz_principal1, beam_sub_matriz_principal2, beam_sub_matriz_secundaria

# Definimos las variables simbolicas
beam_xcoord = sp.symbols('x')
beam_mod_elas = sp.symbols('E')
beam_area = sp.symbols('A')
beam_long = sp.symbols('L')
beam_inercia = sp.symbols(r"I_{\text{z}}")
densidad = sp.symbols('\rho')
acel_grav = sp.symbols('g')


# Definimos las funciones interpolacion
N1_u_val = 1 - 3 * (beam_xcoord / beam_long)*(beam_xcoord / beam_long) + 2*(beam_xcoord / beam_long)*(beam_xcoord / beam_long)*(beam_xcoord / beam_long)
N1_rot_val = -beam_xcoord + 2 *beam_xcoord*beam_xcoord / beam_long - beam_xcoord*beam_xcoord*beam_xcoord / (beam_long*beam_long)
N2_u_val = 3 * (beam_xcoord / beam_long)*(beam_xcoord / beam_long) - 2*(beam_xcoord / beam_long)*(beam_xcoord / beam_long)*(beam_xcoord / beam_long)
N2_rot_val = beam_xcoord*beam_xcoord / beam_long - beam_xcoord*beam_xcoord*beam_xcoord / (beam_long*beam_long)

# Definimos las fuerzas
#beam_f = sp.symbols(r"{f_{\text{e}}}")
vec_inter_funct = sp.Matrix([N1_u_val, N1_rot_val, N2_u_val, N2_rot_val])

beam_f_gen = sp.integrate(vec_inter_funct, beam_xcoord)

latexfuncts.export_latex(beam_f_gen, "/home/axel/FEMpract1/report/sections/sec1_results", 'fuerza_gen', mat_no_brackets=True)

# Definimos las matrices del apartado 2

beam_mat_rig_local = beam_matriz_rigidez_local_elemento(beam_mod_elas, beam_inercia, beam_long)

#