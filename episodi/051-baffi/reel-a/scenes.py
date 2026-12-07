import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "engine"))
from fi import *
from fx import *
from g51 import *
import fx
W, H = 1080, 1920
FY = 1300
SB = (40, 640, 1040, 1300)
MT = "mappa: Natural Earth · schema non in scala"
FT = "Fonti: Banca d'Italia · Wikipedia · Il Foglio · L'Unità (1979, 1989) · QuiFinanza · Banca di Piacenza · LegnanoNews · Doppiozero · DirittoBancario"

V = {
 0: [("L'uomo", "Chi controllava\n*le banche*", "i:badge_v|LA VIGILANZA · SCHEMA"), ("arrestato", "*Arrestato*", "i:cell|SCHEMA"), ("governatore", "Il suo capo,\nil *governatore*", "i:cbank|BANCA D'ITALIA · SCHEMA"), ("incriminato", "*Incriminato*", "stamp:INCRIMINATO")],
 1: [("Roma", "*Roma*", "cal:1979|24 MAR"), ("Mario", "Mario\n*Sarcinelli*", "fig:suit|SARCINELLI"), ("capo", "Vicedirettore\n*generale*", "i:cbank|BANCA D'ITALIA · SCHEMA"), ("arrestato", "*Arrestato*", "fig:police|L'ARRESTO")],
 2: [("governatore", "Paolo *Baffi*", "fig:man|BAFFI"), ("67", "*67 anni*", "big:67|ANNI"), ("evita", "Niente carcere\n*per l'età*", "i:prison|SCHEMA"), ("L'accusa", "*L'accusa*", "i:insprep_arrow|IL RAPPORTO · SCHEMA"), ("sarda", "Una banca\n*sarda*", "i:bankold|CREDITO INDUSTRIALE SARDO · SCHEMA")],
 3: [("Più", "*Più di 100*\neconomisti", "i:economists|L'APPELLO · SCHEMA"), ("appello", "Un *appello*", "big:135|FIRME SECONDO L'UNITÀ"), ("autunno", "Baffi\n*lascia*", "cal:1979|OTT")],
 4: [("giorno", "*11 giugno 1981*", "cal:1981|11 GIU"), ("prosciolti", "*Prosciolti*", "i:scalesok|DA OGNI ACCUSA"), ("Dopo", "Dopo più\ndi *2 anni*", "big:810|GIORNI DALL'ACCUSA")],
 5: [("Baffi", "Le parole\ndi *Baffi*", "i:openbook|LA SUA LETTURA"), ("complesso", "Politico\naffaristico\n*giudiziario*", "i:question|SECONDO BAFFI"), ("Mai", "*Mai accertato*", "i:court|DA UN TRIBUNALE")],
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
