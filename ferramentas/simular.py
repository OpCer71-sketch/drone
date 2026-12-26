#!/usr/bin/env python3
"""Voa o drone no simulador oficial (SITL) do ArduCopter com o peso, os motores e a bateria deste projeto.

Preparo (Linux x86-64): python3 -m venv venv && venv/bin/pip install pymavlink
  curl -O https://firmware.ardupilot.org/Copter/stable/SITL_x86_64_linux_gnu/arducopter && chmod +x arducopter
Uso: venv/bin/python ferramentas/simular.py ./arducopter [cenario ...]
A cerca do arquivo de parâmetros é de 300 m; os cenários de 2 km a ampliam só no simulador."""
import json, math, os, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
os.environ["MAVLINK20"] = "1"
from pymavlink import mavutil
sys.path.insert(0, str(Path(__file__).resolve().parent))
import calculos as c
R = Path(__file__).resolve().parent.parent
LAT, LON = -15.0, -47.0            # ponto fictício
# dist = m na ida; vento em m/s, contrário na volta; evento ao chegar no ponto mais longe
CEN = {
    "filmagem_300m": dict(dist=280, vento=3, parado=360),
    "ida_volta_2km_calmo": dict(dist=2000, vento=0),
    "ida_volta_2km_vento5": dict(dist=2000, vento=5),
    "ida_volta_2km_vento8": dict(dist=2000, vento=8),
    "2km_perde_radio": dict(dist=2000, vento=5, evento="radio"),
    "2km_campo_1000m": dict(dist=2000, vento=5, alt=1000),
    "cerca_300m": dict(dist=2000, vento=3, cerca=300),
    "autonomia_parado": dict(dist=20, vento=2, parado=3000),
}

def modelo():
    m = c.massa()/1000
    return dict(mass=m, diagonal_size=c.DIAG/1000, refSpd=15, refAngle=22, refVoltage=15.2,   # arrasto: estimado
                refCurrent=c.pairado_w()/15.2, refAlt=0, refBatRes=0.018, maxVoltage=16.8, battCapacityAh=5.0,
                hoverThrOut=0.36, propExpo=0.55, refRotRate=200, pwmMin=1000, pwmMax=2000, spin_min=0.12, spin_max=0.95,
                slew_max=0, disc_area=4*math.pi*(c.HELICE/2000)**2, mdrag_coef=0.10, num_motors=4)

def voar(nome, inst, binario):
    cen = CEN[nome]; d = Path(tempfile.mkdtemp(prefix="drone_"))
    (d/"drone.json").write_text(json.dumps(modelo()))
    cerca = cen.get("cerca", 2100 if cen["dist"] > 300 else 300)
    (d/"sim.param").write_text(f"SERIAL1_PROTOCOL,-1\nSERIAL2_PROTOCOL,-1\nSERIAL6_PROTOCOL,-1\nMOT_PWM_TYPE,0\nRSSI_TYPE,0\nOSD_TYPE,0\nLOG_BACKEND_TYPE,0\nBATT_MONITOR,4\n"
        f"SIM_WIND_SPD,{cen['vento']}\nSIM_WIND_DIR,180\nSIM_WIND_TURB,{1 if cen['vento'] > 2 else 0}\nSIM_BATT_VOLTAGE,16.8\nFENCE_RADIUS,{cerca}\n"
        + "".join(f"INS_ACC{n}OFFS_{e},0.001\nINS_ACC{n}SCAL_{e},1.001\n" for n in ("", "2") for e in "XYZ"))   # sensor já calibrado
    p = subprocess.Popen([str(Path(binario).resolve()), "--model", "bfx:drone.json", "--speedup", "15", "-I", str(inst), "-w",
        "--home", f"{LAT},{LON},{cen.get('alt', 0)},0", "--defaults", f"{R/'ardupilot/drone.param'},sim.param"],
        cwd=d, stdout=open(d/"log.txt", "w"), stderr=subprocess.STDOUT)
    r = dict(dmax=0, hmax=0, incl=0, msgs=[]); s = {}
    try:
        for _ in range(20):
            try: m = mavutil.mavlink_connection(f"tcp:127.0.0.1:{5760+10*inst}", retries=1); break
            except OSError: time.sleep(.5)
        m.wait_heartbeat(timeout=20)
        m.mav.request_data_stream_send(1, 1, 0, 10, 1); rc = [1500, 1500, 1000, 1500, 1000, 1000, 1000, 1000]
        def pump(cond, limite, radio=True):
            t0 = s.get("t", 0); w0 = ult = time.time()
            while time.time()-w0 < 400:
                if radio and time.time()-ult > .02: m.mav.rc_channels_override_send(1, 1, *rc); ult = time.time()
                x = m.recv_match(blocking=True, timeout=.02)
                if x is None: continue
                k = x.get_type()
                if k == "GLOBAL_POSITION_INT":
                    s["t"] = x.time_boot_ms/1000; s["h"] = x.relative_alt/1000
                    s["d"] = math.hypot((x.lat/1e7-LAT)*111320, (x.lon/1e7-LON)*111320*math.cos(math.radians(LAT))); s["vz"] = x.vz/100
                    if s.get("arm"): r["dmax"] = max(r["dmax"], s["d"])      # antes do GPS a posição é 0,0
                    r["hmax"] = max(r["hmax"], s["h"])
                    if s["h"] > .5: r["vtoque"] = s["vz"]
                elif k == "ATTITUDE": r["incl"] = max(r["incl"], math.degrees(max(abs(x.roll), abs(x.pitch))))
                elif k == "BATTERY_STATUS": s["mah"] = x.current_consumed
                elif k == "HEARTBEAT" and x.get_srcComponent() == 1: s["arm"] = bool(x.base_mode & 128); s["modo"] = x.custom_mode
                elif k == "STATUSTEXT": r["msgs"].append((round(s.get("t", 0)), x.text))
                elif k == "EKF_STATUS_REPORT": s["ekf"] = x.flags
                if cond(): return True
                if s.get("t", 0)-t0 > limite: return False
            return False
        cmd = lambda c_, *a: m.mav.command_long_send(1, 1, c_, 0, *(list(a)+[0]*(7-len(a))))
        pump(lambda: s.get("ekf", 0) & 16 and s.get("t", 0) > 30, 90)
        for _ in range(20):                    # acelerado, os 10 s do desarme automático passam em menos de 1 s real: insiste
            m.set_mode(4); cmd(400, 1)                                       # GUIDED + armar
            if not pump(lambda: s.get("arm"), 5): continue
            t0 = s["t"]; cmd(22, 0, 0, 0, 0, 0, 0, 40)
            if pump(lambda: s["h"] > 1 or not s["arm"], 12) and s["arm"]: break
        else: raise RuntimeError("não decolou")
        if not pump(lambda: s["h"] > 38, 60): raise RuntimeError(f"não subiu: {s} {r['msgs'][-6:]}")
        r["mah_sub"] = s["mah"]; t1 = s["t"]
        alvo = int((LAT+cen["dist"]/111320)*1e7)
        m.mav.set_position_target_global_int_send(0, 1, 1, 6, 0b110111111000, alvo, int(LON*1e7), 40, 0, 0, 0, 0, 0, 0, 0, 0)
        if "cerca" in cen:                                                   # destino fora da cerca é recusado: empurra por velocidade
            def empurra():
                if s["t"]-s.get("tv", 0) > .5:
                    s["tv"] = s["t"]; m.mav.set_position_target_global_int_send(0, 1, 1, 6, 0b110111000111, 0, 0, 0, 10, 0, 0, 0, 0, 0, 0, 0)
                return s["modo"] != 4
            r["cerca_rtl"] = pump(empurra, 120) and s["modo"] == 6
            if not r["cerca_rtl"]: raise RuntimeError("a cerca não agiu")
        else: pump(lambda: s["d"] > cen["dist"]-5 or s["modo"] != 4, 900)
        r["mah_ida"] = s["mah"]; r["t_ida"] = s["t"]-t1
        if cen.get("parado"): pump(lambda: s["modo"] != 4, cen["parado"])
        r["t_volta_ini"], r["mah_volta_ini"] = s["t"], s["mah"]; r["d_volta"] = s["d"]
        if cen.get("evento") == "radio":
            m.mav.param_set_send(1, 1, b"SIM_RC_FAIL", 1, 9); m.mav.rc_channels_override_send(1, 1, *[0]*8)
            if not pump(lambda: s["modo"] == 6, 20, radio=False): raise RuntimeError("não voltou sem rádio")
        elif s["modo"] == 4: m.set_mode(6)
        ok = pump(lambda: not s["arm"], 900, radio=cen.get("evento") != "radio")
        r.update(ok=ok, t=s["t"]-t0, mah=s["mah"], erro=s["d"])
    except Exception as e: r.update(ok=False, falha=str(e) or repr(e))
    finally: p.kill(); p.wait()
    return nome, r

if __name__ == "__main__":
    nomes = sys.argv[2:] or list(CEN); ruins = 0
    with ThreadPoolExecutor(2) as ex:
        for nome, r in ex.map(lambda a: voar(a[1], a[0]+20, sys.argv[1]), enumerate(nomes)):
            ruins += not r["ok"]
            if "t" in r: print(f"{nome:22} {'ok ' if r['ok'] else 'FALHOU'} {r['t']/60:5.1f} min | bateria {r['mah']/50:3.0f}% | ida até {r['dmax']:5.0f} m | alt {r['hmax']:.0f} m | "
                  f"volta começou com {100-r['mah_volta_ini']/50:.0f}% | toque {r.get('vtoque', 0):.1f} m/s | erro {r['erro']:.1f} m | incl. máx {r['incl']:.0f}°")
            else: print(nome, "FALHOU", r.get("falha"))
            for t, x in r["msgs"]:
                if any(k in x.lower() for k in ("fail", "batt", "fence", "breach", "crash", "error", "prearm", "arm:")): print("     ", t, x)
    sys.exit(bool(ruins))
