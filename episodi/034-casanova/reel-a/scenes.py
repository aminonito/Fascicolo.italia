import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "engine"))
from fi import *
from fx import *
from cas import *
import cas
import fx
W, H = 1080, 1920
FY = 1300
SB = (40, 640, 1040, 1300)
MT = "mappa: Natural Earth · schema non in scala"
FT = "Fonti: Britannica · Casanova, Storia della mia fuga (memorie) · invenicetoday · History Hit · History Daily · Hérodote · italyguides"

V = {
 0: [("Una", "Una sbarra\ndi *ferro*", "i:spike|LA SBARRA APPUNTITA"), ("Bibbia", "Nascosta in\nuna *Bibbia*", "i:bible_pasta|SOTTO UN PIATTO DI PASTA"), ("Giacomo", "Giacomo\n*Casanova*", "i:nophoto|SAGOMA · NESSUN RITRATTO"),
     ("detenuto", "A un altro\n*detenuto*", "i:priest|IL COMPAGNO")],
 1: [("Venezia", "Venezia\n*1755*", "cal:LUG|1755"), ("arrestano", "L'*arresto*", "i:handcuffs|L'ARRESTO"), ("Piombi", "I *Piombi*", "pal:1"), ("condanna", "La\n*condanna*", "big:5 anni|di carcere")],
 2: [("Con", "Un buco sotto\nil *letto*", "i:hole|SCHEMA"), ("letto", "", "pal:2"), ("spostano", "Spostato\ndi *cella*", "i:cell|UN'ALTRA CELLA"), ("cella", "", "stamp:PIANO FALLITO")],
 3: [("Allora", "La sbarra\na *Balbi*", "i:bible_pasta|LA BIBBIA E LA PASTA"), ("soffitto", "Il buco nel\n*soffitto*", "pal:3"), ("notte", "31 ottobre\n*1756*", "cal:31 OTT|1756"),
     ("tetto", "Sul tetto\ndi *piombo*", "pal:4")],
 4: [("Corde", "Corde di\n*lenzuola*", "i:sheets|LE LENZUOLA"), ("abbaino", "Un\n*abbaino*", "pal:5"), ("mattino", "Al\n*mattino*", "i:keys|LA GUARDIA APRE"), ("credendoli", "Chiusi dentro\n*per sbaglio?*", "pal:6")],
 5: [("Poi", "In\n*gondola*", "i:gondola|VERSO MESTRE"), ("Alpi", "Fino a\n*Parigi*", "map:Venezia>Bolzano>Monaco>Parigi"), ("quindici", "*15 mesi*\ndall'arresto", "big:15 mesi|26/7/1755 - 31/10/1756"), ("storia", "La storia\n*completa*", "logo")],
}

def stage(sc, cmd, t0, t1, i):
    k, _, arg = cmd.partition(":"); p = arg.split("|") if arg else []
    if k == "i":
        sc.add(Icon(p[0], (540, 930), t0, t1, size=560, label=(p[1] if len(p) > 1 and p[1] else None)), "pop")
    elif k == "cal":
        sc.add(Calendar((540, 920), 420, [(t0, p[0], p[1])], t0, t1), "paper")
    elif k == "big":
        sc.add(Big(p[0], (540, 900), t0, t1, size=(420 if len(p[0]) <= 3 else (170 if len(p[0]) < 9 else 130)), color=GOLD, sub=p[1]))
    elif k == "stamp":
        sc.add(Stamp(arg, (540, 1250), t0, t1, size=100, rot=-8))
    elif k == "map":
        pts = arg.split(">")
        ll = [WPL[q] for q in pts]
        lo0, lo1 = min(x for x, y in ll) - 4, max(x for x, y in ll) + 4; la0, la1 = min(y for x, y in ll) - 3, max(y for x, y in ll) + 3
        cen = ((lo0 + lo1) / 2, (la0 + la1) / 2); z = min(960 / (lo1 - lo0), 620 / (la1 - la0) * 0.75)
        routes = [dict(pts=[pts[j], pts[j + 1]], t=t0 + 0.4 + 0.8 * j, d=0.9, icon="person", color=RED) for j in range(len(pts) - 1)]
        sc.add(WorldMap(SB, [(t0, cen, z * 0.9), (t1 or t0 + 6, cen, z)], t0, t1,
                        pins=[dict(at=q, label=q.upper(), t=t0 + 0.2 + 0.4 * j, side=("r" if j == len(pts) - 1 else "l"), color=(GOLD if j == 0 else RED)) for j, q in enumerate(pts)],
                        routes=routes, title=MT))
    elif k == "pal":
        sc.add(Img(cas.palace_img(int(arg), 1040, 444), (540, 930), t0, t1, anim="pop", shadow=False), "pop")
        sc.add(Text("Palazzo Ducale · schema semplificato · non in scala", (540, 1190), t0, t1, size=30, fnt=COURR, color=GREY, anchor="mm"))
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
