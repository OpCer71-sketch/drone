#!/usr/bin/env python3
"""Peso, equilíbrio, força e tempo de voo do minidrone. Só usa a biblioteca padrão."""
import math
DIAG = 120.0                 # mm entre motores opostos
RM = DIAG/2
XY = RM/math.sqrt(2)
HELICE = 65.0
EMPUXO = 30.0                # g por motor 8520 com hélice de 65 mm (valor usado pelo simulador do Flix)
AMP_MAX = 2.0                # A por motor no máximo: estimativa para 8520 a ~3,6 V
ESP_A = 0.15
BAT_MAH, USAVEL = 650, 0.8
# nome: (g, x, y, z) em mm; y = frente, z = cima, 0 = topo da placa central
MASSAS = {
    "4 motores 8520":        (20.0, 0, 0, -9),
    "4 hélices":             (2.0, 0, 0, 5),
    "corpo impresso":        (13.5, 0, 0, -5),
    "ponte da placa":        (2.5, 0, 0, 8),
    "ESP32 D1 Mini":         (6.0, 0, 0, 13),
    "sensor GY-521":         (2.0, 0, 0, 3),
    "transistores e fios":   (6.0, 0, 0, 2),
    "bateria 650 mAh 1S":    (18.0, 0, 0, -9),
    "elásticos e fita":      (1.0, 0, 0, -5),
}
CAMERA = {"ESP32-CAM": (10.0, 0, 30, 31), "suporte da câmera": (2.0, 0, 25, 18)}
def massa(cam=False): return sum(v[0] for v in MASSAS.values()) + (sum(v[0] for v in CAMERA.values()) if cam else 0)
def acel(cam=False): return massa(cam)/(4*EMPUXO)            # fração de acelerador no pairado
def corrente(cam=False):                                      # I ~ T^1,5
    return 4*AMP_MAX*acel(cam)**1.5 + ESP_A + (0.25 if cam else 0)
def minutos(cam=False): return BAT_MAH/1000*USAVEL/corrente(cam)*60
def inercia(cam=False):
    itens = dict(MASSAS); itens.update(CAMERA if cam else {})
    ix = iy = iz = 0.0
    for n, (g, x, y, z) in itens.items():
        m = g/1000
        r2 = (XY/1000)**2 if n.startswith("4 ") else (0.018**2 if n == "corpo impresso" else 0.010**2)
        ix += m*(r2 + (y*y+z*z)*1e-6); iy += m*(r2 + (x*x+z*z)*1e-6); iz += m*(2*r2 + (x*x+y*y)*1e-6)
    return ix, iy, iz
if __name__ == "__main__":
    for cam in (False, True):
        print(("com câmera" if cam else "sem câmera"), f"| {massa(cam):.0f} g | força/peso {1/acel(cam):.2f} | acelerador parado {acel(cam):.0%} | "
              f"{corrente(cam):.1f} A | ~{minutos(cam):.1f} min (melhor caso)")
    print(f"pico {4*AMP_MAX+ESP_A:.1f} A; bateria 25C entrega {BAT_MAH/1000*25:.0f} A | folga entre hélices {2*XY-HELICE:.1f} mm")
    print("inércia", " ".join(f"{i:.2e}" for i in inercia()))
