import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "engine"))
from fi import *
from fx import *
from g50 import *
import fx
W, H = 1080, 1920
FY = 1300
SB = (40, 640, 1040, 1300)
MT = "mappa: Natural Earth · schema non in scala"
FT = "Fonti: Wikipedia · Univ. di Chicago (Encyclopaedia Romana) · Discover · Focus · italia.it · Engramma · Smithsonian · The Art Newspaper"

V = {
 0: [("Due", "Due *navi*\nantiche", "i:rship|SCHEMA · NON IN SCALA"), ("settanta", "Circa\n*70 metri*", "big:70|METRI CIRCA"), ("duemila", "Quasi\n*2.000 anni*", "i:wreck|SUL FONDO DEL LAGO · SCHEMA"), ("lago", "Un piccolo\n*lago*", "i:lake|LAGO DI NEMI · SCHEMA")],
 1: [("Sono", "L'imperatore\n*Caligola*", "i:emperor|SAGOMA"), ("lago", "Il lago\ndi *Nemi*", "i:crater|VICINO A ROMA · SCHEMA"), ("secoli", "Per *secoli*", "i:diver|I TENTATIVI"), ("nessuno", "Nessuno\n*ci riesce*", "i:hook|DAL 1446")],
 2: [("1928", "*1928-1932*", "cal:1928|LE POMPE"), ("abbassato", "Il lago\n*si abbassa*", "i:lake_low|OLTRE 20 METRI"), ("venti", "Con le *pompe*", "i:pump|SCHEMA"), ("navi", "Le navi\n*all'aria*", "i:rope50|IL RECUPERO · SCHEMA")],
 3: [("Finiscono", "Un *museo*", "i:hangar|COSTRUITO APPOSTA · SCHEMA"), ("notte", "*31 maggio*\n1944", "cal:1944|31 MAG"), ("incendio", "Un *incendio*", "i:hangar_fire|RICOSTRUZIONE · SCHEMA"), ("distrugge", "Le navi\n*distrutte*", "i:ash|SCHEMA")],
 4: [("commissione", "La *commissione*", "i:report|1944"), ("tedeschi", "Accusa i\n*soldati tedeschi*", "stamp:SECONDO LA COMMISSIONE"), ("libro", "Un *libro*\ndel 2023", "i:sidebook|ALTAMURA E PAOLUCCI"), ("alleata", "Artiglieria\n*alleata*?", "i:shell|UN'ALTRA IPOTESI"), ("versioni", "Versioni\n*diverse*", "i:question|NON COINCIDONO")],
 5: [("2017", "*2017*", "cal:2017|NEW YORK"), ("pavimento", "Un pezzo di\n*pavimento*", "i:mosaic|SCHEMA · NON L'ORIGINALE"), ("tavolino", "Un *tavolino*", "i:mtable|SCHEMA")],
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
        sc.add(Stamp(arg, (760, 1250), t0, t1, size=90, rot=-8))
    elif k == "map":
        pts = arg.split(">")
        ll = [WPL[q] for q in pts]
        lo0, lo1 = min(x for x, y in ll) - 4, max(x for x, y in ll) + 4; la0, la1 = min(y for x, y in ll) - 3, max(y for x, y in ll) + 3
        cen = ((lo0 + lo1) / 2, (la0 + la1) / 2); z = min(960 / (lo1 - lo0), 620 / (la1 - la0) * 0.75)
        routes = [dict(pts=[pts[j], pts[j + 1]], t=t0 + 0.4 + 0.8 * j, d=0.9, icon="person", color=RED) for j in range(len(pts) - 1)]
        sc.add(WorldMap(SB, [(t0, cen, z * 0.9), (t1 or t0 + 6, cen, z)], t0, t1,
                        pins=[dict(at=q, label=q.upper(), t=t0 + 0.2 + 0.4 * j, side=("r" if j == len(pts) - 1 else "l"), color=(GOLD if j == 0 else RED)) for j, q in enumerate(pts)],
                        routes=routes, title=MT))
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
