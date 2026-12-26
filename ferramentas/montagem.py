#!/usr/bin/env python3
"""Confere interferência entre as peças e gera as vistas em ilustracoes/.  Requer cadquery (traz o VTK)."""
import itertools, sys
from pathlib import Path
import cadquery as cq
sys.path.insert(0, str(Path(__file__).resolve().parent))
import calculos as c, pecas as p

R = Path(__file__).resolve().parent.parent
def giro(s, a): return s.rotate((0, 0, 0), (0, 0, 1), a)
def cil(x, y, z, r, h): return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)
PLA, ESC, MET, HEL = (.96, .55, .15), (.13, .13, .15), (.55, .57, .6), (.25, .5, .85)
itens = {"placa inferior": (p.placa(False), PLA), "placa superior": (p.placa(True), PLA), "bandeja": (p.bandeja(), PLA),
         "suporte câmera": (p.suporte_camera(), PLA), "suporte fpv": (p.suporte_fpv(), PLA), "mastro gps": (p.mastro_gps(), PLA),
         "pilha": (p.caixa(-20.8, 20.8, -21, 21, 12, 32), (.1, .4, .2)),
         "bateria": (p.caixa(-23, 23, -86, 59, 48, 84), (.25, .3, .55)),
         "câmera de ação": (p.caixa(-35.5, 35.5, 57.5, 89.5, -30, 14), ESC),
         "câmera fpv": (p.caixa(-9.5, 9.5, 50, 70, 17.5, 36.5), ESC),
         "gps": (p.caixa(-11, 11, -113, -91, 100, 108), (.85, .85, .8))}
for i, a in enumerate(p.A45):
    x, y = p.pol(c.RM, a)
    itens[f"suporte motor {i+1}"] = (giro(p.suporte_motor(), a), PLA)
    itens[f"tubo {i+1}"] = (giro(cq.Workplane("YZ", origin=(c.TUBO_INI, 0, 0)).circle(5).circle(4).extrude(c.TUBO_L), a), ESC)
    itens[f"motor {i+1}"] = (cil(x, y, 9, 14, 19), MET)
    itens[f"hélice {i+1}"] = (cil(x, y, 28, c.HELICE/2, 9), HEL)      # disco varrido, com 9 mm de altura
ruim = 0
bbs = {n: s.val().BoundingBox() for n, (s, _) in itens.items()}
for a, b in itertools.combinations(itens, 2):
    A, B = bbs[a], bbs[b]
    if any(getattr(A, k+"max") <= getattr(B, k+"min") or getattr(B, k+"max") <= getattr(A, k+"min") for k in "xyz"): continue
    v = itens[a][0].intersect(itens[b][0]); vol = sum(s.Volume() for s in v.solids().vals())
    aperto = a.startswith("placa") and b.startswith("tubo") and vol < 20      # o canal morde o tubo de propósito
    if vol > 1 and not aperto and not (a.startswith("motor") and b.startswith("hélice")): ruim += 1; print(f"INTERFERE {a} x {b}: {vol:.0f} mm3")
print("interferências:", ruim)

import vtk
def vista(arq, pos, cima=(0, 0, 1), escala=190, foco=(0, 0, 15)):
    ren = vtk.vtkRenderer(); ren.SetBackground(1, 1, 1)
    for n, (s, cor) in itens.items():
        ver, tri = s.val().tessellate(0.15, 0.25)
        pts, cel = vtk.vtkPoints(), vtk.vtkCellArray()
        for q in ver: pts.InsertNextPoint(q.x, q.y, q.z)
        for t in tri:
            cel.InsertNextCell(3); [cel.InsertCellPoint(k) for k in t]
        pd = vtk.vtkPolyData(); pd.SetPoints(pts); pd.SetPolys(cel)
        m = vtk.vtkPolyDataMapper(); m.SetInputData(pd); ac = vtk.vtkActor(); ac.SetMapper(m)
        ac.GetProperty().SetColor(*cor); ac.GetProperty().SetOpacity(.22 if n.startswith("hélice") else 1); ren.AddActor(ac)
    w = vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.SetMultiSamples(8); w.SetSize(1100, 800); w.AddRenderer(ren)
    cam = ren.GetActiveCamera(); cam.SetPosition(*pos); cam.SetFocalPoint(*foco); cam.SetViewUp(*cima); cam.ParallelProjectionOn(); cam.SetParallelScale(escala)
    ren.ResetCameraClippingRange(); w.Render()
    f = vtk.vtkWindowToImageFilter(); f.SetInput(w); f.Update()
    g = vtk.vtkPNGWriter(); g.SetFileName(str(R/"ilustracoes"/arq)); g.SetInputData(f.GetOutput()); g.Write()
vista("montagem.png", (500, 650, 420), escala=165)
vista("vista-superior.png", (0, 0, 900), (0, 1, 0), 195)
vista("vista-lateral.png", (900, 0, 25), escala=135, foco=(0, 0, 25))
