import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "engine"))
from fi import *
from fx import *
from g61 import *
import fx
W, H = 1080, 1920
FY = 1300
SB = (40, 640, 1040, 1300)
MT = "mappa: Natural Earth · schema non in scala"
FT = "Fonti: famous-trials.com · USHMM · History.com · Larousse · Jewish Encyclopedia (1906) · marxists.org (cronologia Reinach) · Penn Libraries"

V = {
 0: [("foglio", "*Un foglio*\nstrappato", "i:bordereau|IL FOGLIO · RICOSTRUZIONE"), ("cestino.", "*Dal cestino*", "i:basket|IL CESTINO · SCHEMA"), ("innocente", "*Innocente*", "fig:police|UN UFFICIALE"), ("un'isola", "*Oltre 4 anni*\nsu un'isola", "i:island|L'ISOLA · SCHEMA")],
 1: [("Parigi,", "*Parigi*\n1894", "cal:1894|SET"), ("cestino", "Il *cestino*", "i:basket|L'AMBASCIATA TEDESCA · SCHEMA"), ("tedesco", "Il *controspionaggio*", "i:magnifier|IL CONTROSPIONAGGIO FRANCESE"), ("elenco", "Un *elenco*", "doc:ELENCO DI DOCUMENTI|non firmato · non datato|note militari riservate|RICOSTRUZIONE GRAFICA")],
 2: [("Sospettano", "Il *sospetto*", "i:question|CHI L'HA SCRITTO?"), ("capitano", "Alfred\n*Dreyfus*", "fig:police|CAPITANO DREYFUS"), ("calligrafia,", "La *calligrafia*", "ii:inkpen|IL SUO SCRITTO|bordereau|IL FOGLIO"), ("somiglia.", "", "stamp:SOMIGLIA?")],
 3: [("Processo", "*Porte chiuse*", "i:court|IL PROCESSO · SCHEMA"), ("fascicolo", "Il fascicolo\n*segreto*", "i:dossier_secret|NON MOSTRATO ALLA DIFESA"), ("biglietto", "Un *biglietto*", "i:envelope|TRA DUE ADDETTI MILITARI"), ("Panizzardi", "Il colonnello\n*Panizzardi*", "i:tricolor_it|L'ADDETTO ITALIANO"), ("D.", "", "stamp:\"D...\"")],
 4: [("Condannato,", "*Condannato*", "i:gavel|22 DICEMBRE 1894"), ("degradato", "*Degradato*\n5 gennaio 1895", "i:sword_broken|LA DEGRADAZIONE · SCHEMA"), ("Diavolo.", "Isola del\n*Diavolo*", "map:Parigi>Isola del Diavolo")],
 5: [("Poi", "La *scoperta*", "i:petitbleu|UNA NUOVA PROVA · SCHEMA"), ("storici", "Il *vero autore*\nsecondo gli storici", "fig:suit|ESTERHAZY"), ("assolve.", "*Assolto*", "i:gavel|11 GENNAIO 1898")],
 6: [("Zola", "Émile\n*Zola*", "i:quill|LO SCRITTORE · SCHEMA"), ("J'accuse.", "*J'accuse*", "i:jaccuse|13 GENNAIO 1898 · RICOSTRUZIONE"), ("1906", "*12 luglio*\n1906", "cal:1906|12 LUG"), ("cancellata:", "*Innocente*", "i:legion|RIABILITATO"), ("dodici", "", "big:12|QUASI 12 ANNI DOPO")],
 7: [("storia", "", "follow")],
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
