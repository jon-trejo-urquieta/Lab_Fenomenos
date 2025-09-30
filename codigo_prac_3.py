# -*- coding: utf-8 -*-
"""
Created on Tue Sep 30 14:21:47 2025

@author: Jonathan Trejo
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

# --- 1. Extracción y Preparación de Datos ---

# Eje X: Altura media (∆h1) y su incertidumbre (cm)
h1_media = np.array([16.5, 15.3, 13.52, 12.0, 10.4, 8.4, 6.8, 5.0, 3.4, 1.5])
h1_incertidumbre = np.array([0.28, 0.14, 0.15, 0.08, 0.07, 0.12, 0.06, 0.25, 0.13, 0.21])

# Eje Y: Presión media (p2) y su incertidumbre (Pa)
p2_media = np.array([1618.65, 1502.89, 1338.08, 1177.20, 1033.91, 833.85, 682.78, 498.35, 331.58, 137.34])
p2_incertidumbre = np.array([9.81, 5.39, 22.37, 25.02, 8.24, 9.81, 8.24, 20.60, 10.79, 11.97])

# NOTA IMPORTANTE: Para la regresión lineal, la altura debe estar en metros (m)
# para que la pendiente tenga unidades de (Pa/m), que es (kg/m^2 * s^2), es decir, rho * g.
h1_media_m = h1_media / 100.0  # Convertir cm a m
h1_incertidumbre_m = h1_incertidumbre / 100.0 # Convertir incertidumbre también

# --- 2. Ajuste Lineal (Regresión de Mínimos Cuadrados) ---

# Ajuste P = m*h + b
slope, intercept, r_value, p_value, std_err = linregress(h1_media_m, p2_media)

# Calcular los puntos para la línea de ajuste
h_fit = np.linspace(h1_media_m.min() - 0.01, h1_media_m.max() + 0.01, 100)
p_fit = slope * h_fit + intercept

# Crear la etiqueta para la ecuación
ecuacion_recta = f'$P = {slope:.2f}h + {intercept:.2f}$'
rho_g_teorico = 9810 # rho=1000 kg/m^3 * g=9.81 m/s^2

# --- 3. Generación del Gráfico ---

plt.figure(figsize=(10, 6))

# 3.1. Gráfico de Dispersión con Barras de Error
# Eje X (horizontal): Incertidumbre de la altura (convertida a metros)
# Eje Y (vertical): Incertidumbre de la presión
plt.errorbar(
    h1_media_m, p2_media,
    xerr=h1_incertidumbre_m, yerr=p2_incertidumbre,
    fmt='o', capsize=5, color='black', ecolor='gray',
    label='Datos Experimentales ($\Delta h_1$ vs $P_2$)'
)

# 3.2. Línea de Ajuste Lineal
plt.plot(h_fit, p_fit, color='red', linestyle='-', 
         label=f'Ajuste Lineal\n({ecuacion_recta}, $R^2={r_value**2:.4f}$)')

# 3.3. Configuración y Etiquetas
plt.xlabel('Altura del Líquido ($\Delta h_1$) [m]')
plt.ylabel('Presión ($P_2$) [Pa]')

# 3.4. Mostrar la Pendiente y el Valor Teórico (Rho * g)
plt.text(
    0.05, 0.85, 
    f'Pendiente (Experimental) $\\rho g = {slope:.2f}$ Pa/m\n$\\rho g$ (Teórico) $\\approx {rho_g_teorico:.2f}$ Pa/m',
    transform=plt.gca().transAxes,
    fontsize=10,
    bbox=dict(facecolor='white', alpha=0.7, edgecolor='black', boxstyle='round,pad=0.5')
)

plt.grid(True, linestyle='--', alpha=0.7)
plt.legend(loc='lower right')
plt.tight_layout()
plt.show()


def Sy(V,masa,m,b):
    sum1=0
    for i in range(len(V)):
        sum1=sum1+(masa[i]-m*V[i]-b)**2
    return np.sqrt((sum1)/(len(V)-2))

def Sm(V,masa,Sy):
    sum1=0
    sum2=0
    for i in range(len(V)):
        sum1=sum1+V[i]**2
        sum2=sum2+V[i]
    return Sy*np.sqrt(len(V)/(len(V)*sum1-sum2**2))

esey=Sy(h1_media*0.01,p2_media, slope,intercept)
print(esey)
print(Sm(h1_media*0.01,p2_media,esey))