"""Genera los conjuntos de datos del Vol. 4 (Radiometría para ingeniería).

Uso:  python3 generar_datos.py      (desde datos/generadores/)
Requiere numpy y scipy. Las semillas son fijas: el resultado es reproducible.
Los scripts de las prácticas (scripts/*.m, MATLAB/Octave) generan datos
estadísticamente equivalentes; estos archivos son la versión de referencia
publicada, para que todos los lectores trabajen con los mismos números.
"""
import numpy as np, os, datetime
from scipy.signal import fftconvolve
from scipy.optimize import brentq

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
FECHA = '2026-12-03'

def escribe_csv(ruta, encabezado, columnas, datos, fmt):
    ruta = os.path.join(RAIZ, ruta)
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, 'w', encoding='utf-8') as f:
        for linea in encabezado:
            f.write('# ' + linea + '\n')
        f.write(','.join(columnas) + '\n')
        for fila in datos:
            f.write(','.join(fm % v for fm, v in zip(fmt, fila)) + '\n')
    print('escrito', ruta)

# ---------------------------------------------------------------- CIE
V = np.array([
 [380,0.00004,0.000589],[390,0.00012,0.002209],[400,0.0004,0.00929],[410,0.0012,0.03484],
 [420,0.0040,0.0966],[430,0.0116,0.1998],[440,0.023,0.3281],[450,0.038,0.455],[460,0.060,0.567],
 [470,0.091,0.676],[480,0.139,0.793],[490,0.208,0.904],[500,0.323,0.982],[510,0.503,0.997],
 [520,0.710,0.935],[530,0.862,0.811],[540,0.954,0.650],[550,0.995,0.481],[560,0.995,0.3288],
 [570,0.952,0.2076],[580,0.870,0.1212],[590,0.757,0.0655],[600,0.631,0.03315],[610,0.503,0.01593],
 [620,0.381,0.00737],[630,0.265,0.003335],[640,0.175,0.001497],[650,0.107,0.000677],[660,0.061,0.0003129],
 [670,0.032,0.0001480],[680,0.017,0.0000715],[690,0.0082,0.00003533],[700,0.0041,0.00001780],
 [710,0.0021,0.00000914],[720,0.00105,0.00000478],[730,0.00052,0.000002546],[740,0.00025,0.000001379],
 [750,0.00012,0.000000760],[760,0.00006,0.000000425],[770,0.00003,0.0000002413],[780,0.000015,0.0000001390]])
escribe_csv('cie/V_lambda_10nm.csv',
  ['Funciones de eficiencia luminosa espectral CIE: fotópica V(lambda) (CIE 1924) y escotópica Vp(lambda) (CIE 1951).',
   'Pasos de 10 nm. Usadas en: cap. 3 (figura 3.3), apéndice A.2.',
   'Eficacias: K = 683 lm/W * V ; Kp = 1700 lm/W * Vp (aprox.).',
   'Fuente de los valores: tablas CIE (ver CIE S 017 e ISO 23539/CIE S 010). Transcritos del material de M. Strojnik y cotejados.',
   'V oficial de la CIE en pasos de 5 nm: ver V_lambda_5nm.csv (este archivo se conserva por compatibilidad).',
   'columnas: lambda_nm [nm], V [1], Vp [1]', 'fecha: '+FECHA],
  ['lambda_nm','V','Vp'], V, ['%d','%.6g','%.6g'])

# ---------------------------------------------------------------- V(lambda) oficial CIE, pasos de 5 nm
# Fuente: CIE 018:2019, Tabla 6 (CIE 1931 colour-matching functions, 2 degree observer, 1 nm),
# archivo original sin modificar en cie/CIE_xyz_1931_2deg.csv (md5 17cca777db64b17170f06f67ce9d3ab7),
# DOI 10.25039/CIE.DS.xvudnb9b. Por definición, y_bar(lambda) = V(lambda) (CIE 1924).
cie = np.loadtxt(os.path.join(RAIZ, 'cie', 'CIE_xyz_1931_2deg.csv'), delimiter=',')
l5 = np.arange(360, 831, 5)
V5 = np.array([cie[cie[:, 0] == l, 2][0] for l in l5])
# V'(lambda): archivo oficial cie/CIE_sle_scotopic.csv (CIE 018:2019, Tabla 2; md5 3e45714a429d02e5d1f2a752226d7698), 380-780 nm
sco = np.loadtxt(os.path.join(RAIZ, 'cie', 'CIE_sle_scotopic.csv'), delimiter=',')
Vp5 = np.array([sco[sco[:, 0] == l, 1][0] if 380 <= l <= 780 else np.nan for l in l5])
escribe_csv('cie/V_lambda_5nm.csv',
  ['Funciones de eficiencia luminosa espectral CIE en pasos de 5 nm.',
   'V(lambda): fotópica CIE 1924 = y_bar del observador colorimétrico CIE 1931 de 2 grados, de 360 a 830 nm,',
   'tomada sin redondear del archivo oficial CIE_xyz_1931_2deg.csv (CIE 018:2019, Tabla 6; DOI 10.25039/CIE.DS.xvudnb9b).',
   'Vp(lambda): escotópica CIE 1951, de 380 a 780 nm (nan fuera de ese intervalo), tomada sin redondear del archivo oficial',
   'CIE_sle_scotopic.csv (CIE 018:2019, Tabla 2).',
   'Usadas en: cap. 3 (figura 3.3), apéndice A.2 (tabla A.2). Eficacias: K = 683 lm/W * V ; Kp = 1700 lm/W * Vp (aprox.).',
   'columnas: lambda_nm [nm], V [1], Vp [1]', 'fecha: 2026-12-04'],
  ['lambda_nm','V','Vp'], np.column_stack([l5, V5, Vp5]), ['%d','%.7g','%.6g'])
# tabla LaTeX del apéndice (tres bloques de columnas)
def fmt(x):
    if np.isnan(x): return ''
    return '\\num{%s}' % ('%.4g' % x)
n = len(l5); k = int(np.ceil(n/3)); filas = []
for i in range(k):
    celdas = []
    for j in range(3):
        m = i + j*k
        celdas += [str(l5[m]), fmt(V5[m]), fmt(Vp5[m])] if m < n else ['', '', '']
    filas.append(' & '.join(celdas) + r'\\')
with open(os.path.join(RAIZ, '..', 'apendices', 'tabla-Vlambda.tex'), 'w', encoding='utf-8') as f:
    f.write('% Generado por datos/generadores/generar_datos.py desde datos/cie/V_lambda_5nm.csv; no editar a mano.\n')
    f.write('\n'.join(filas) + '\n')
print('escrito V 5 nm')

# ---------------------------------------------------------------- P1 Sol con estenopo
def p01(p_mm=1.0, delta_deg=0.533, L=2.0, px=0.05, ruido=0.02, semilla=11):
    rng = np.random.default_rng(semilla)
    D = np.radians(delta_deg)*L*1e3
    n = int(np.ceil((D+p_mm)*1.6/px)); n += n % 2
    x = (np.arange(n)-n/2)*px; X, Y = np.meshgrid(x, x); R = np.hypot(X, Y)
    sol = np.clip((D/2-R)/px+0.5, 0, 1); orif = np.clip((p_mm/2-R)/px+0.5, 0, 1); orif /= orif.sum()
    img = fftconvolve(sol, orif, mode='same') + ruido*rng.standard_normal(sol.shape)
    return x, img, D
x, img, D = p01()
ruta = os.path.join(RAIZ, 'sinteticos/P01_sol_estenopo'); os.makedirs(ruta, exist_ok=True)
np.savetxt(os.path.join(ruta, 'imagen_sintetica_p1mm.csv'), img, delimiter=',', fmt='%.5f',
  header=('Práctica 1: imagen sintética del Sol formada por un estenopo (matriz de intensidad relativa).\n'
          'Parámetros: diámetro angular 0.533 grados, distancia estenopo-pantalla L = 2.000 m, orificio p = 1.0 mm,\n'
          'píxel 0.050 mm en el plano de la pantalla, ruido gaussiano 2 % del nivel central, semilla 11.\n'
          f'Imagen geométrica D = {D:.4f} mm. Origen en el centro de la matriz. Generador: datos/generadores/generar_datos.py.\n'
          'Uso: aplicar el procesamiento del contorno al 50 % y recuperar el diámetro angular (sesgo esperado < 0.2 %).\n'
          'fecha: '+FECHA), comments='# ')
print('escrito P01')

# ---------------------------------------------------------------- P2 coseno (Fresnel, ventana n=1.5)
def tau_fresnel(th, n=1.5):
    th = np.radians(np.asarray(th, float)); st = np.sin(th)/n; ct = np.sqrt(1-st**2); ci = np.cos(th)
    rs = ((ci-n*ct)/(ci+n*ct))**2; rp = ((n*ci-ct)/(n*ci+ct))**2
    return 1-(rs+rp)/2
rng = np.random.default_rng(22)
th = np.arange(-85, 86, 5.0); th0 = 1.0
S = np.cos(np.radians(th-th0))*tau_fresnel(th-th0)/tau_fresnel(0)
S = S*(1+0.005*rng.standard_normal(th.size))
# f2 de referencia (ISO/CIE 19476, 5.5.3), sin ruido ni error de cero:
# f(theta) = S/(S0 cos theta) - 1;  f2 = integral de 0 a 85 grados de |f| sin(2 theta) d(theta), theta en radianes
tt = np.linspace(0, 85, 8501); f = tau_fresnel(tt)/tau_fresnel(0) - 1
w = np.sin(2*np.radians(tt)); f2 = np.trapezoid(np.abs(f)*w, np.radians(tt))
escribe_csv('sinteticos/P02_coseno/respuesta_angular_sintetica.csv',
  ['Práctica 2: respuesta angular sintética de un detector con ventana de vidrio (n = 1.5), normalizada a S(0) = 1.',
   'Modelo: S(theta) = cos(theta - theta0) * tau_Fresnel(theta - theta0)/tau_Fresnel(0), luz no polarizada.',
   'Perturbaciones: error de cero theta0 = +1.0 grados; ruido relativo 0.5 % (semilla 22).',
   f'Índice f2 (ISO/CIE 19476) sin perturbaciones, de 0 a 85 grados: {100*f2:.2f} %.',
   'columnas: theta_grados [grados], S_rel [1], u_S_rel [1]', 'fecha: '+FECHA],
  ['theta_grados','S_rel','u_S_rel'], np.column_stack([th, S, 0.005*np.abs(S)]), ['%.1f','%.5f','%.5f'])

# ---------------------------------------------------------------- P3 disco
rng = np.random.default_rng(1)
b = np.r_[np.arange(10, 101, 5), np.arange(125, 501, 25)].astype(float)
K, a, b0, r = 1.0, 25.0, 3.0, 0.005
S = K*a**2/(a**2+(b+b0)**2)*(1+r*rng.standard_normal(b.size))
escribe_csv('sinteticos/P03_disco/irradiancia_eje_sintetica.csv',
  ['Práctica 3: señal sintética en el eje de una fuente difusa circular (disco lambertiano).',
   'Modelo: S(b) = K a^2/(a^2 + (b + b0)^2) con K = 1, a = 25 mm, b0 = 3 mm; ruido relativo 0.5 % (semilla 1).',
   'b es la distancia leída en el riel; b0 es el error de cero de la escala.',
   'Resultado esperado del ajuste de K, a y b0 (300 repeticiones): sin sesgo; s(K) = 0.8 %, s(a) = 0.08 mm, s(b0) = 0.11 mm.',
   'columnas: b_mm [mm], S_rel [1], u_S_rel [1]', 'fecha: '+FECHA],
  ['b_mm','S_rel','u_S_rel'], np.column_stack([b, S, r*np.abs(S)]), ['%.1f','%.6f','%.6f'])

# ---------------------------------------------------------------- tablas de ejemplos del libro
ab = np.array([1, 0.5, 0.2, 0.1, 0.05])
escribe_csv('ejemplos/cap04_error_fuente_puntual.csv',
  ['Cap. 4, tabla 4.1: error de la aproximación de fuente puntual en el eje de un disco lambertiano.',
   'error = (a/b)^2 ; b/D = 1/(2 a/b).', 'columnas: a_sobre_b [1], b_sobre_D [1], error_rel [1]', 'fecha: '+FECHA],
  ['a_sobre_b','b_sobre_D','error_rel'], np.column_stack([ab, 1/(2*ab), ab**2]), ['%.2f','%.1f','%.4f'])
I = 100/(4*np.pi); h = 2.5; E = lambda x: I*h/(h*h+x*x)**1.5
filas = [[s, 2*E(s/2), E(0)+E(s), 2*E(s/2)/(E(0)+E(s))] for s in [2, 3, 4, 5]]
escribe_csv('ejemplos/cap04_dos_lamparas.csv',
  ['Cap. 4, ejemplo «Dos lámparas sobre una mesa»: lámparas isotrópicas de 100 W (I = 7.96 W/sr) a h = 2.5 m, separación s.',
   'columnas: s_m [m], E_centro [W/m^2], E_bajo_lampara [W/m^2], cociente [1]', 'fecha: '+FECHA],
  ['s_m','E_centro','E_bajo_lampara','cociente'], filas, ['%.1f','%.3f','%.3f','%.3f'])
filas = [[rho, f, rho/(1-rho*(1-f))] for rho in [0.90, 0.95, 0.97, 0.98, 0.99] for f in [0.01, 0.02, 0.05]]
escribe_csv('ejemplos/cap04_multiplicador_esfera.csv',
  ['Cap. 4, ecuación de la esfera integradora: multiplicador M = rho/[1 - rho(1 - f)].',
   'columnas: rho [1], f_puertos [1], M [1]', 'fecha: '+FECHA],
  ['rho','f_puertos','M'], filas, ['%.2f','%.2f','%.2f'])
print('listo')
