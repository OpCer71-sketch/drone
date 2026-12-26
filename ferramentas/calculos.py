#!/usr/bin/env python3
"""Contas do drone: peso, centro de gravidade, potência, autonomia e folgas. Só usa a biblioteca padrão."""
import math

# --- geometria (mm); x = direita, y = frente, z = cima; z=0 no eixo dos braços ---
DIAG = 300                 # entre motores opostos
RM = DIAG/2
MOTOR_XY = RM/math.sqrt(2)
HELICE = 152.4             # 6 pol
TUBO_D, TUBO_DI = 10.0, 8.0
TUBO_INI, TUBO_FIM = 27.0, 138.0
TUBO_L = TUBO_FIM - TUBO_INI
Z_HELICE = 33

# --- massas: nome -> (g, y, z). *pecas impressas: ver pecas.py ---
MASSAS = {
    "motores (4 x 30 g)":            (120, 0, 20),
    "hélices (4)":                   (20, 0, 33),
    "tubos de carbono (4)":          (20, 0, 0),
    "controladora + ESC 4 em 1":     (45, 0, 22),
    "bateria 4S 5000 mAh":           (500, -13.5, 66),
    "câmera de ação":                (125, 74, -10),
    "câmera FPV":                    (10, 60, 27),
    "transmissor de vídeo + antena": (20, -60, 20),
    "GPS com bússola":               (12, -102, 104),
    "receptor + antena":             (4, -50, 14),
    "fios, XT60, capacitor":         (55, -15, 15),
    "parafusos e espaçadores":       (60, 0, 5),
    "cinta, velcro, borrachas":      (20, 0, 45),
    "peças impressas":               (290, 0, 2),
}

# --- motor 2306 2400 KV + hélice 6x3,5, ensaio miniquadtestbench (g, W) a ~16 V ---
ENSAIO = [(532, 133), (957, 304), (1461, 580)]
EMPUXO_MAX = 1461
K = sum(p/t**1.5 for t, p in ENSAIO)/len(ENSAIO)      # P = K*T^1,5
FOLGA_K = 1.15             # abaixo do menor ponto medido e com ar turbulento: 15% pior
ELETRONICA_W = 12          # controladora, GPS, rádio, câmera e transmissor de vídeo
BATERIA_WH = 5.0*14.8
USAVEL = 0.80

def massa(): return sum(m for m, _, _ in MASSAS.values())
def cg():
    m = massa(); return tuple(sum(v[0]*v[i] for v in MASSAS.values())/m for i in (1, 2))
def pairado_w(m=None):
    return 4*FOLGA_K*K*((m or massa())/4)**1.5 + ELETRONICA_W
def autonomia_min(m=None): return BATERIA_WH*USAVEL/pairado_w(m)*60

if __name__ == "__main__":
    m = massa(); y, z = cg()
    print(f"peso {m} g | CG y {y:+.1f} mm, z {z:+.1f} mm")
    print(f"empuxo/peso {4*EMPUXO_MAX/m:.1f} | por motor no pairado {m/4:.0f} g ({m/4/EMPUXO_MAX:.0%} do máximo)")
    print(f"K = {K:.5f}; ajuste x ensaio: " + ", ".join(f"{t} g {K*t**1.5:.0f}/{p} W" for t, p in ENSAIO))
    w = pairado_w(); print(f"pairado {w:.0f} W, {w/14.8:.1f} A | autonomia com 80% da bateria {autonomia_min():.1f} min")
    print("folga hélice-hélice (lado)", round(2*MOTOR_XY - HELICE, 1), "mm")
    d = lambda x, yy: math.hypot(MOTOR_XY-x, MOTOR_XY-yy) - HELICE/2
    print("folga hélice-bandeja", round(d(38, 55), 1), "| hélice-bateria", round(d(23, 53), 1), "mm (em planta)")
    I = math.pi/64*(TUBO_D**4 - TUBO_DI**4); braco = RM - 68
    F = EMPUXO_MAX/1000*9.81
    print(f"braço: tensão {F*braco*TUBO_D/2/I:.0f} MPa a pleno (carbono aguenta centenas) | "
          f"frequência ~{math.sqrt(3*70000*I/braco**3*1000/0.060)/2/math.pi:.0f} Hz (engaste ideal)")
    print("tubo total", 4*TUBO_L, "mm")
