#!/usr/bin/env python3
"""Gera as peças impressas (STL e STEP) e a vista do conjunto.  Requer: pip install cadquery trimesh
Uso: python pecas.py            Eixos: x = direita, y = frente, z = cima; z=0 no eixo dos braços."""
import math, sys
from pathlib import Path
import cadquery as cq
sys.path.insert(0, str(Path(__file__).resolve().parent))
import calculos as c

R = Path(__file__).resolve().parent.parent
FURO3 = 3.3                 # passagem de M3 na impressão
TUBO = c.TUBO_D + 0.3       # folga do encaixe; confira no gabarito antes
PAREDE = 9.0                # espessura de cada placa central
A45 = (45, 135, 225, 315)

def pol(r, ang, lado=0.0):
    a = math.radians(ang)
    return (r*math.cos(a) - lado*math.sin(a), r*math.sin(a) + lado*math.cos(a))
def furos(pts, d=FURO3, h=200): return cq.Workplane("XY", origin=(0, 0, -h/2)).pushPoints(pts).circle(d/2).extrude(h)
def caixa(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1-x0, y1-y0, z1-z0, centered=False).translate((x0, y0, z0))

PINO = [pol(45, a) for a in A45]                                  # atravessa placa, tubo e espaçador
APERTO = [pol(55, a, s*9.5) for a in A45 for s in (-1, 1)]        # lados do tubo
STACK = [(sx*15.25, sy*15.25) for sx in (-1, 1) for sy in (-1, 1)]
FRENTE = [(32.2, 45.6), (-32.2, 45.6)]                            # dois dos furos APERTO

def placa(topo):
    b = cq.Workplane("XY").rect(48, 48).extrude(PAREDE)
    for a in (45, 135):
        b = b.union(cq.Workplane("XY").slot2D(2*76, 31).extrude(PAREDE).rotate((0, 0, 0), (0, 0, 1), a))
    for a in A45:                                                 # meio canal: aperta 0,2 mm antes de encostar
        t = cq.Workplane("YZ", origin=(c.TUBO_INI-0.5, 0, -0.2)).circle(TUBO/2).extrude(80)
        b = b.cut(t.rotate((0, 0, 0), (0, 0, 1), a))
    b = b.cut(furos(PINO + APERTO + STACK)).cut(furos([(0, 0)], 14))
    if not topo:                                                  # cabeças dos parafusos da pilha embutidas
        b = b.cut(cq.Workplane("XY", origin=(0, 0, PAREDE-4)).pushPoints(STACK).circle(3.2).extrude(5))
    return b if topo else b.mirror("XY")

def suporte_motor():
    """Encaixe do tubo, mesa do motor e perna. Desenhado com o braço no eixo +x."""
    rm, z1 = c.RM, 9.0
    b = cq.Workplane("XY", origin=(rm, 0, z1-4)).circle(16).extrude(4)
    b = b.union(caixa(106, rm, -9, 9, -8, z1)).edges("|X and <Z").chamfer(2)
    perna = (cq.Workplane("XY", origin=(121, 0, -56)).rect(12, 8).workplane(offset=50).rect(24, 14).loft())
    b = b.union(perna)
    b = b.cut(cq.Workplane("YZ", origin=(100, 0, 0)).circle(TUBO/2).extrude(c.TUBO_FIM + 0.5 - 100))
    m = [(rm+sx*8, sy*8) for sx in (-1, 1) for sy in (-1, 1)]
    b = b.cut(cq.Workplane("XY", origin=(0, 0, -20)).pushPoints(m).circle(FURO3/2).extrude(60))
    b = b.cut(cq.Workplane("XY", origin=(0, 0, -20)).pushPoints(m).circle(3.4).extrude(20 + z1 - 4))   # cabeças
    b = b.cut(cq.Workplane("XY", origin=(rm, 0, -20)).circle(4).extrude(60))                          # eixo
    return b.cut(cq.Workplane("XZ", origin=(111, 20, 0)).circle(FURO3/2).extrude(40))                  # pino M3 lateral

def bandeja():
    b = cq.Workplane("XY").box(76, 110, 4, centered=(True, True, False)).edges("|Z").fillet(6)
    vaz = [caixa(-14, 14, y, y+24, -1, 9) for y in (-44, -12, 20)]
    vaz += [caixa(s*24-3, s*24+3, y, y+26, -1, 9) for s in (-1, 1) for y in (-26, 0)]
    for v in vaz: b = b.cut(v.edges("|Z").fillet(2))
    return b.cut(furos(PINO)).translate((0, 0, PAREDE + 35))

def suporte_camera():
    """Calha para câmera de ação (até 72 x 34 mm), abaixo das hélices. Imprimir deitada de lado."""
    z0 = -PAREDE
    b = caixa(-39, 39, 39, 57, z0-4, z0).union(caixa(-39, 39, 53, 57, -34, z0)).union(caixa(-39, 39, 53, 93, -34, -30))
    b = b.union(caixa(-39, 39, 90, 93, -30, -25))                                    # ressalto da frente
    b = b.cut(furos(FRENTE))
    for s in (-1, 1):                                                                # passa-cinta e alívio
        b = b.cut(caixa(s*22-2, s*22+2, 59, 87, -40, -20)).cut(caixa(s*22-2, s*22+2, 50, 60, -28, -16))
    return b.cut(caixa(-14, 14, 62, 84, -40, -20))

def suporte_fpv():
    z = PAREDE
    b = caixa(-39, 39, 39, 52, z, z+3)
    for s in (-1, 1): b = b.union(caixa(min(s*9.8, s*12.8), max(s*9.8, s*12.8), 39, 66, z, z+28))
    b = b.cut(caixa(-20, 20, 53, 70, z-1, z+7))                                      # livra a câmera de ação
    b = b.cut(furos(FRENTE))
    return b.cut(cq.Workplane("YZ", origin=(-20, 60, z+18)).slot2D(9, 2.3, 90).extrude(40))

def mastro_gps():
    z = PAREDE
    b = caixa(-39, 39, -52, -39, z, z+3).union(caixa(-9, 9, -108, -39, z, z+3))
    b = b.union(caixa(-7, 7, -108, -96, z, 98))
    nerv = cq.Workplane("YZ", origin=(-2, 0, 0)).polyline([(-97, z+2), (-54, z+2), (-97, z+36)]).close().extrude(4)
    b = b.union(nerv).union(cq.Workplane("XY", origin=(0, -102, 88)).rect(14, 12).workplane(offset=10).rect(27, 27).loft())
    b = b.union(caixa(-13.5, 13.5, -115.5, -88.5, 98, 100))
    b = b.cut(furos([(x, -y) for x, y in FRENTE]))
    for h in (25, 50, 70): b = b.cut(caixa(-20, 20, -103.5, -100.5, h, h+4))           # abraçadeiras
    return b

def gabarito():
    """Primeira impressão: três encaixes de tubo e três furos, para achar a folga certa da impressora."""
    b = caixa(0, 62, 0, 18, 0, 10)
    for i, f in enumerate((0.2, 0.3, 0.4)):
        b = b.cut(cq.Workplane("XZ", origin=(10+i*16, 20, 7.5)).circle((c.TUBO_D+f)/2).extrude(30))
        b = b.cut(cq.Workplane("XY", origin=(57, 4+i*5, -1)).circle((3.1+i*0.1)/2).extrude(20))
    return b.cut(caixa(-1, 52, -1, 30, 7.5, 20))

def deitar(p, eixo=None, ang=0):
    if eixo: p = p.rotate((0, 0, 0), eixo, ang)
    bb = p.val().BoundingBox()
    return p.translate((-(bb.xmin+bb.xmax)/2, -(bb.ymin+bb.ymax)/2, -bb.zmin))

# nome: (peça no lugar, giro para imprimir, quantidade, material, fração do volume maciço)
PECAS = {
    "0-gabarito":        (gabarito(), None, 1, "PETG", 0.7),
    "1-placa-inferior":  (placa(False), None, 1, "PETG", 0.72),
    "2-placa-superior":  (placa(True), ((1, 0, 0), 180), 1, "PETG", 0.72),
    "3-suporte-motor":   (suporte_motor(), ((1, 0, 0), 180), 4, "PETG", 0.85),
    "4-bandeja-bateria": (bandeja(), None, 1, "PETG", 0.95),
    "5-suporte-camera":  (suporte_camera(), ((0, 1, 0), 90), 1, "TPU ou PETG", 0.95),
    "6-suporte-fpv":     (suporte_fpv(), None, 1, "PETG", 0.95),
    "7-mastro-gps":      (mastro_gps(), None, 1, "PETG", 0.8),
}

if __name__ == "__main__":
    import trimesh
    sai = R/"impressao"; total = mom = 0
    print(f"{'peça':20}{'qtd':>4}{'mesa (mm)':>20}{'g cada':>8}  malha")
    for nome, (p, giro, q, mat, frac) in PECAS.items():
        assert len(p.solids().vals()) == 1, f"{nome}: {len(p.solids().vals())} corpos soltos"
        d = deitar(p, *(giro or ()))
        cq.exporters.export(d, str(sai/f"{nome}.stl"), tolerance=0.05, angularTolerance=0.2)
        cq.exporters.export(d, str(sai/f"{nome}.step"))
        t = trimesh.load(sai/f"{nome}.stl"); e = t.extents; g = t.volume/1000*1.27*frac
        assert t.is_watertight and max(e[:2]) <= 120 and e[2] <= 120, (nome, e)
        if q and nome[0] != "0": total += g*q; mom += g*q*(0 if q == 4 else p.val().Center().y)
        print(f"{nome:20}{q:>4}{e[0]:>8.0f} x{e[1]:>4.0f} x{e[2]:>4.0f}{g:>8.0f}  ok")
    print(f"total no drone: {total:.0f} g | y médio {mom/total:+.1f} mm")
