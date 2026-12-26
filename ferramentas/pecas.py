#!/usr/bin/env python3
"""Gera as peças (STL e STEP), confere encaixes e desenha as vistas.  Requer: pip install cadquery trimesh"""
import itertools, math, sys
from pathlib import Path
import cadquery as cq
sys.path.insert(0, str(Path(__file__).resolve().parent))
import calculos as c
R = Path(__file__).resolve().parent.parent
MOTOR = 8.5; FOLGA = 0.15          # troque FOLGA conforme o gabarito
FURO = MOTOR + FOLGA; FORA = FURO + 2.4
TOPO, BASE = 2.0, -19.0
XY = c.XY
CANTOS = [(sx*XY, sy*XY) for sx in (-1, 1) for sy in (-1, 1)]
PINOS = [(sx*14.5, sy*20.5) for sx in (-1, 1) for sy in (-1, 1)]
def cx(x0, x1, y0, y1, z0, z1): return cq.Workplane("XY").box(x1-x0, y1-y0, z1-z0, centered=False).translate((x0, y0, z0))
def cil(x, y, z0, z1, r): return cq.Workplane("XY", origin=(x, y, z0)).circle(r).extrude(z1-z0)

def corpo():
    b = cx(-19, 19, -26, 26, 0, TOPO).edges("|Z").fillet(5)
    for a in (45, 135): b = b.union(cx(-c.RM, c.RM, -2.5, 2.5, -4, TOPO).rotate((0, 0, 0), (0, 0, 1), a))
    b = b.cut(cx(-11.5, 11.5, -21, 21, -5, 0))                            # nervuras param onde fica a bateria
    for x, y in CANTOS: b = b.union(cil(x, y, BASE, TOPO, FORA/2))
    for x, y in CANTOS:
        b = b.cut(cil(x, y, BASE+1.2, TOPO+1, FURO/2)).cut(cil(x, y, BASE-1, BASE+2, 3.2))    # motor entra por cima; fundo segura
        s = 1 if x > 0 else -1
        b = b.cut(cx(min(x, x-s*8), max(x, x-s*8), y-1.2, y+1.2, BASE-1, -5))                 # rasgo: fios e aperto
    for x, y in PINOS: b = b.cut(cil(x, y, -1, 3, 1.35))
    for s in (-1, 1):                                                                         # elástico da bateria e encaixe da câmera
        for y in (-12, 12): b = b.cut(cx(min(s*15, s*17), max(s*15, s*17), y-2.5, y+2.5, -1, 3))
        b = b.cut(cx(s*8-1.6, s*8+1.6, 22, 24.2, -1, 3))
    for y in (-14, 14): b = b.cut(cil(0, y, -5, 3, 3.5))                                       # passagem dos fios
    return b
def ponte():
    b = cx(-17, 17, -23, 23, 9, 10.4).edges("|Z").fillet(4).cut(cx(-9, 9, -15, 15, 8, 11))
    for x, y in PINOS: b = b.union(cil(x, y, TOPO, 9.5, 2.4)).union(cil(x, y, 0.2, 9.5, 1.2))
    return b
def camera():
    b = cx(-11, 11, 24.4, 26, TOPO, 12).union(cx(-14.5, 14.5, 24.4, 26, 10.8, 34)).cut(cx(-8, 8, 24, 27, 14, 29))
    b = b.union(cx(-11, 11, 20, 26, TOPO, TOPO+1.6))
    for s in (-1, 1): b = b.union(cx(s*8-1.4, s*8+1.4, 22.2, 24, -1.6, TOPO+1))
    return b
def protetor():
    """Opcional: arco que encaixa por fora do tubo do motor (um por canto). Desenhado no canto +x +y."""
    x, y = XY, XY
    anel = cil(x, y, -13, -9, FORA/2+1.7).cut(cil(x, y, -14, -8, FORA/2+0.1))
    arco = cil(x, y, -13, -11.4, 37).cut(cil(x, y, -14, -8, 35.2))
    corte = cq.Workplane("XY", origin=(x, y, -14)).polyline([(0, 0), (60, -22), (60, 60), (-22, 60)]).close().extrude(6)
    b = anel.union(arco.intersect(corte))
    for a in (-10, 45, 100): b = b.union(cx(FORA/2+0.6, 36, -1.1, 1.1, -13, -10.6).rotate((0, 0, 0), (0, 0, 1), a).translate((x, y, 0)))
    return b.cut(cil(x, y, -14, -8, FORA/2+0.1))
def gabarito():
    b = cx(0, 44, 0, 14, 0, 8)
    for i, f in enumerate((0.0, 0.15, 0.3)): b = b.cut(cil(8+i*14, 7, -1, 9, (MOTOR+f)/2))
    for i in range(3): b = b.cut(cx(7+i*14, 9+i*14, 10, 15, -1, 9))
    return b.cut(cx(-1, 1, 5, 9, -1, 9))                                  # entalhe marca o lado do furo menor
# nome: (peça, girar 180, quantidade, fração do maciço)
PECAS = {"0-gabarito": (gabarito(), 0, 1, 1), "1-corpo": (corpo(), 1, 1, 1), "2-ponte": (ponte(), 1, 1, 1),
         "3-suporte-camera": (camera(), 2, 1, 1), "4-protetor-opcional": (protetor(), 0, 4, 1)}
def exporta():
    import trimesh
    for n, (p, g, q, fr) in PECAS.items():
        assert len(p.solids().vals()) == 1, (n, len(p.solids().vals()))
        d = p.rotate((0, 0, 0), (1, 0, 0), {0: 0, 1: 180, 2: -90}[g]); bb = d.val().BoundingBox()
        d = d.translate((-(bb.xmin+bb.xmax)/2, -(bb.ymin+bb.ymax)/2, -bb.zmin))
        cq.exporters.export(d, str(R/f"impressao/{n}.stl"), tolerance=0.03, angularTolerance=0.15); cq.exporters.export(d, str(R/f"impressao/{n}.step"))
        t = trimesh.load(R/f"impressao/{n}.stl"); e = t.extents
        assert t.is_watertight and max(e) <= 120, (n, e)
        print(f"{n:22} x{q} {e[0]:4.0f} x{e[1]:4.0f} x{e[2]:4.0f} mm  {t.volume/1000*1.24*fr:5.1f} g cada (PLA)")
PLA, ESC, MET, HEL, VER = (.96, .55, .15), (.12, .12, .14), (.6, .62, .66), (.25, .5, .85), (.1, .35, .6)
def itens(cam):
    I = {"corpo": (corpo(), PLA), "ponte": (ponte(), PLA), "bateria": (cx(-10, 10, -21.5, 21.5, -8.5, -.2), (.75, .75, .8)),
         "sensor": (cx(-8, 8, -10.5, 10.5, 3.2, 6.5), VER), "esp32": (cx(-15.5, 15.5, -19.5, 19.5, 11.4, 16), ESC)}
    if cam: I["suporte câmera"] = (camera(), PLA); I["câmera"] = (cx(-13.5, 13.5, 26.2, 34, 11, 51), ESC)
    for i, (x, y) in enumerate(CANTOS):
        I[f"motor {i}"] = (cil(x, y, BASE+1.3, BASE+21.3, MOTOR/2), MET); I[f"hélice {i}"] = (cil(x, y, 4.5, 8.5, c.HELICE/2), HEL)
        if not cam:
            a = {(1, 1): 0, (-1, 1): 90, (-1, -1): 180, (1, -1): 270}[(int(math.copysign(1, x)), int(math.copysign(1, y)))]
            I[f"protetor {i}"] = (protetor().rotate((0, 0, 0), (0, 0, 1), a), (.98, .75, .45))
    return I
def confere(I):
    ruim = 0; B = {n: s.val().BoundingBox() for n, (s, _) in I.items()}
    for a, b in itertools.combinations(I, 2):
        if any(getattr(B[a], k+"max") <= getattr(B[b], k+"min") or getattr(B[b], k+"max") <= getattr(B[a], k+"min") for k in "xyz"): continue
        v = sum(s.Volume() for s in I[a][0].intersect(I[b][0]).solids().vals())
        if v > .5: ruim += 1; print(f"INTERFERE {a} x {b}: {v:.1f} mm3")
    return ruim
def vista(I, arq, pos, cima=(0, 0, 1), escala=80, foco=(0, 0, 0)):
    import vtk
    ren = vtk.vtkRenderer(); ren.SetBackground(1, 1, 1)
    for n, (s, cor) in I.items():
        ver, tri = s.val().tessellate(.08, .2); p, q = vtk.vtkPoints(), vtk.vtkCellArray()
        for v in ver: p.InsertNextPoint(v.x, v.y, v.z)
        for t in tri:
            q.InsertNextCell(3)
            for k in t: q.InsertCellPoint(k)
        d = vtk.vtkPolyData(); d.SetPoints(p); d.SetPolys(q); m = vtk.vtkPolyDataMapper(); m.SetInputData(d); a = vtk.vtkActor(); a.SetMapper(m)
        a.GetProperty().SetColor(*cor); a.GetProperty().SetOpacity(.22 if n.startswith("hélice") else 1); ren.AddActor(a)
    w = vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.SetMultiSamples(8); w.SetSize(1100, 800); w.AddRenderer(ren)
    k = ren.GetActiveCamera(); k.SetPosition(*pos); k.SetFocalPoint(*foco); k.SetViewUp(*cima); k.ParallelProjectionOn(); k.SetParallelScale(escala)
    ren.ResetCameraClippingRange(); w.Render(); f = vtk.vtkWindowToImageFilter(); f.SetInput(w); f.Update()
    g = vtk.vtkPNGWriter(); g.SetFileName(str(R/"ilustracoes"/arq)); g.SetInputData(f.GetOutput()); g.Write()
if __name__ == "__main__":
    exporta(); A, B = itens(False), itens(True); print("interferências:", confere(A) + confere(B))
    vista(A, "montagem.png", (260, 340, 260)); vista(B, "com-camera.png", (260, 340, 200)); vista(A, "por-baixo.png", (220, 300, -330))
