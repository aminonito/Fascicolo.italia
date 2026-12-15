import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "engine"))
from fi import *
from fx import *
from g67 import *
import fx
W, H = 1080, 1920
FY = 1300
SB = (40, 640, 1040, 1300)
MT = "mappa: Natural Earth · schema non in scala"
FT = "Fonti: Wikipedia · Essential Vermeer · Museum Boijmans · History Hit · Colby College · CODART · Time 1946"

V = {
 0: [("Rischiava", "Rischiava\nla *pena di morte*", "i:court|L'ACCUSA · 1945"), ("quadro", "Un *quadro*", "i:vframe|UN «VERMEER»"), ("nazisti.", "Venduto\nai *nazisti*", "i:trade|LO SCAMBIO"), ("falso:", "", "stamp:FALSO"), ("dipinto", "L'aveva dipinto\n*lui*", "i:easel|IL PITTORE")],
 1: [("Maggio", "Maggio\n*1945*", "cal:1945|MAG"), ("miniera", "Una miniera\ndi *sale*", "i:saltmine|AUSTRIA · SCHEMA"), ("Göring,", "I quadri\ndi *Göring*", "i:crates_art|LA COLLEZIONE DI GÖRING"), ("Vermeer", "Un *Vermeer*\nmai visto", "i:adultera|CRISTO E L'ADULTERA · SCHEMA")],
 2: [("Chi", "Chi l'ha\n*venduto*?", "i:magnifier|L'INDAGINE"), ("pittore", "Han\n*van Meegeren*", "fig:man|IL PITTORE"), ("arrestato:", "*Arrestato*", "i:handcuffs|ARRESTATO"), ("nemico.", "", "stamp:COLLABORAZIONE?")],
 3: [("confessa:", "La *confessione*", "i:typewriter|IL VERBALE"), ("quadro", "«L'ho dipinto\n*io*»", "i:adultera_x|IL QUADRO DI GÖRING"), ("Cena", "La Cena\ndi *Emmaus*", "i:emmaus|PER UN MUSEO DI ROTTERDAM · 1937"), ("520.000", "*520.000*\nfiorini", "i:fiorini|520.000 FIORINI")],
 4: [("convincere", "Gli *esperti*", "fig:expert|GLI ESPERTI"), ("testimoni", "Davanti ai\n*testimoni*", "i:paintwitness|1945"), ("falso.", "Un nuovo\n*falso*", "i:easel|GESÙ TRA I DOTTORI")],
 5: [("collaborazione", "Accusa\n*caduta*", "i:law|L'ACCUSA CAMBIA"), ("1947", "Novembre\n*1947*", "cal:1947|12 NOV"), ("anno", "*1 anno*\nper falso", "big:1|ANNO"), ("muore", "Muore\npoco *dopo*", "i:heart|FINE 1947")],
 6: [("storia", "", "follow")],
}
def stage(sc, cmd, t0, t1, i):
    k, _, arg = cmd.partition(":"); p = arg.split("|") if arg else []
    if k == "i":
        sc.add(Icon(p[0], (540, 930), t0, t1, size=560, label=(p[1] if len(p) > 1 and p[1] else None)), "pop")
    elif k == "ii":
        for j in range(2):
            sc.add(Icon(p[2 * j], (300 + 480 * j, 930), t0 + 0.35 * j, t1, size=400, label=p[2 * j + 1]), "pop")
    elif k == "fig":
        sc.add(Figure([(t0, 540, FY)], t0, t1, kind=p[0], s=1.6, label=(p[1] + " · SAGOMA")), "pop")
    elif k == "cal":
        sc.add(Calendar((540, 920), 420, [(t0, p[0], p[1])], t0, t1), "paper")
    elif k == "big":
        sc.add(Big(p[0], (540, 900), t0, t1, size=(420 if len(p[0]) <= 3 else (170 if len(p[0]) < 9 else 130)), color=GOLD, sub=p[1]))
    elif k == "stamp":
        sc.add(Stamp(arg, (700, 740), t0, t1, size=min(90, int(90 * 11 / max(11, len(arg)))), rot=-8))
    elif k == "map":
        pts = arg.split(">")
        ll = [WPL[q] for q in pts]
        lo0, lo1 = min(x for x, y in ll) - 4, max(x for x, y in ll) + 4; la0, la1 = min(y for x, y in ll) - 3, max(y for x, y in ll) + 3
        cen = ((lo0 + lo1) / 2, (la0 + la1) / 2); z = min(960 / (lo1 - lo0), 620 / (la1 - la0) * 0.75)
        routes = [dict(pts=[pts[j], pts[j + 1]], t=t0 + 0.4 + 0.8 * j, d=0.9, icon="person", color=RED) for j in range(len(pts) - 1)]
        sc.add(WorldMap(SB, [(t0, cen, z * 0.9), (t1 or t0 + 6, cen, z)], t0, t1,
                        pins=[dict(at=q, label=q.upper(), t=t0 + 0.2 + 0.4 * j, side=("r" if j == len(pts) - 1 else "l"), color=(GOLD if j == 0 else RED)) for j, q in enumerate(pts)],
                        routes=routes, title=MT))
    elif k == "doc":
        sc.add(Img(doc_typed(820, 620, p[0], p[1:], seed=i), (540, 930), t0, t1, anim="drop", rot=-2), "paper")
    elif k == "tl_r":
        sc.add(Icon("obelisk_rome", (540, 930), t0, t1, size=560, label="1956 · 1992 · 1997 · ANCORA A ROMA"), "pop")
    elif k == "follow":
        sc.add(Img(follow_card(940), (540, 900), t0, t1, anim="pop", shadow=False), "hit")
    elif k == "logo":
        sc.add(Img(wordmark(110), (540, 900), t0, t1, anim="pop", shadow=False), "hit")
        sc.add(Pill("SU YOUTUBE · FASCICOLO ITALIA", (540, 1120), t0 + 0.3, t1, size=52, accent=True))

def build(i, dur, a, words):
    used = {}
    def T(p):
        cs = lambda s: re.sub(r"[^\w']", "", s.lower())
        hits = [w for w in words if cs(w[0]) == cs(p)] or [w for w in words if cs(w[0]).startswith(cs(p))]
        n = used.get(p, 0); used[p] = n + 1
        return a + hits[min(n, len(hits) - 1)][1] if hits else a + 0.5
    sc = Scene(dur)
    beats = sorted([(max(a, T(w) - 0.25), tt, cmd) for w, tt, cmd in V[i]])
    beats[0] = (a, beats[0][1], beats[0][2])
    main = [b for b in beats if not b[2].startswith("stamp")]
    for j, (t, tt, cmd) in enumerate(beats):
        nx = [b[0] for b in beats if b[0] > t and b[1]]
        t1 = nx[0] - 0.05 if nx else None
        if tt: sc.add(Text(tt, (540, 300), t, t1, size=100 if len(tt) < 22 else 88, anchor="ma", align="m"))
        nm = [b[0] for b in main if b[0] > t]
        stage(sc, cmd, t, (nm[0] - 0.05 if nm else None), i)
    sc.footer = FT
    return sc
