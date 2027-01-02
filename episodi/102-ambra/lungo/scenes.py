import sys, os, re, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "engine"))
from fi import *
from fx import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "085-demara"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "084-christie"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "083-gand"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "042-cupido"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "082-madoff"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "081-corona"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "080-diari"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "079-hatton"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "086-codice"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "087-dome"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "088-humbert"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "089-goya"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "090-edalji"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "091-tiara"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "092-bakerstreet"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "093-law"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "094-leprince"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "095-leonardo"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "096-whitney"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "097-bancorio"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "098-piltdown"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "099-breitwieser"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "100-horizon"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "101-parretti"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from g99 import *
from g100 import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '101-parretti'))
from g101 import *
from g102 import *
import g102
import g101, g100, g99, g98, g97, g96, g95, g94, g93, g92, g91, g90, g89, g88, g87, g86, g85, g84, g83, g82, g81, g80, g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68, fx
from script import SCENES_H, CH

W, H = 1920, 1080
FY = 870
MAPB = (160, 250, 1760, 880)
RBOX = (260, 240, 1660, 860)
MT = "mappa: Natural Earth · schema non in scala"

SM = "Smithsonian 2007"; WK = "Wikipedia"; GIA = "GIA 2018"; TS = "TASS 2018"; MTI = "Moscow Times 2003"; TZ = "Museo di Carskoe Selo"; HI = "History.com"; RF = "RFE/RL 1997"; AR = "Artnet 2024"; HN = "HistoryNet 2021"; HH = "History Hit 2021"
_f = {0: [SM, WK, GIA, HI, AR], 1: [GIA, WK, SM, HI, TS], 2: [WK, GIA, SM, TS, HN], 3: [WK, SM, GIA, TS, MTI], 4: [GIA, TS, TZ, SM, WK, HI], 5: [SM, GIA, WK, TS, HI, HN],
      6: [WK, SM, GIA, HN, HI, HH], 7: [WK, HH, GIA, HI, HN, TS], 8: [SM, WK, GIA, HI, HN, RF], 9: [SM, RF, WK, GIA, AR, TS], 10: [WK, SM, GIA, TS, MTI, TZ], 11: [WK, SM, GIA, TS, MTI, RF], 12: [SM, WK, GIA, RF], 13: []}
F = {k: "Fonti: " + " · ".join(v) for k, v in _f.items()}
F[13] = "Fonti: tutte in descrizione · ricostruzione a scopo divulgativo"

CHT = {1: "L'oro del *Baltico*", 2: "I *protagonisti*", 3: "Il *dono*", 4: "La *meraviglia*", 5: "Smontata\nin *36 ore*", 6: "*Königsberg*", 7: "La *scomparsa*",
       8: "Le *ricerche*", 9: "La *svolta*", 10: "La *ricostruzione*", 11: "Le *versioni*", 12: "La *lezione*", 13: "Il *verdetto*"}
LASTCH = 13

FIRST = {}
for k, (h, _) in enumerate(SCENES_H):
    FIRST.setdefault(h, k)

BOARD = [("A. SCHLÜTER", "scultore · disegna la stanza", "x"), ("G. WOLFRAM", "maestro della corte danese", "x"), ("TURAU E SCHACHT", "maestri di Danzica", "x"), ("F. GUGLIELMO I", "re di Prussia · la regala", "x"),
         ("PIETRO IL GRANDE", "zar di Russia · la riceve", "x"), ("ELISABETTA", "imperatrice · la fa montare", "x"), ("B. F. RASTRELLI", "architetto · la allarga", "x"), ("A. ROHDE", "museo di Königsberg", "x")]
BXY = [(330, 400), (730, 400), (1130, 400), (1530, 400), (330, 720), (730, 720), (1130, 720), (1530, 720)]

def board_el(n, t0, t1):
    nodes = {}
    for j in range(n + 1):
        nm, role, kind = BOARD[j]
        nodes[f"n{j}"] = dict(xy=BXY[j], name=nm, role=role, t=t0 + (0.2 if j == n else -5), rot=(-3 + 2 * (j % 3)))
    pairs = [(0, 1), (1, 2), (0, 3), (3, 4), (4, 5), (5, 6), (6, 7)]
    links = [(f"n{p}", f"n{q}", t0 - 5 if max(p, q) < n else t0 + 0.6) for p, q in pairs if max(p, q) <= n]
    return Board(nodes, links, t0, t1, cw=200)

from data import SC
V = {i: b for i, (_, _, b) in enumerate(SC)}

def walk(pts, t0, speed=260):
    keys = [(t0, pts[0][0], pts[0][1])]; t = t0
    for p, q in zip(pts, pts[1:]):
        t += math.dist(p, q) / speed; keys.append((t, q[0], q[1]))
    return keys

ALIAS = {"boat75": "cutter85", "book78": "bookc85", "book81": "bookc85", "books84": "openbook", "car79": "car78", "cash80": "cash100", "clapper75": "film85", "commission81": "commission85",
         "diploma": "cert85", "fakepass": "dossier85", "flag74": "destroyer85", "hand80": "hand", "magazine": "weekly85", "magazine37": "weekly85", "medal": "medal0", "prison69": "cell", "hourglass78": "hourglass82", "phone84": "phone2",
         "screen82": "albo85", "ship81": "ship", "theater84": "theater", "treaty1947": "law", "tv80": "tv85", "uniform80": "uniform", "versions73": "versions83", "war84": "destroyer85",
         "globe84": "globe82", "lastletter83": "signal85", "drops": "pharm84", "door": "door78", "hammer": "gavel", "wallet": "wallet78", "police": "cops78", "register": "notebook46", "man": "person51", "suit": "person51b", "handshake": "shake", "money": "coin", "car": "jeep"}
def IC(n): return ALIAS.get(n, n)


def stage(sc, cmd, t0, t1, a, dur, i):
    h = SCENES_H[i][0]
    k, _, arg = cmd.partition(":"); p = arg.split("|") if arg else []
    if k == "wmap": k = "map"
    if k == "h":
        sc.add(Text(arg, (960, 430), t0, t1, size=104, anchor="ma", align="m"))
    elif k == "big":
        sc.add(Big(p[0], (960, 520), t0, t1, size=150 if len(p[0]) < 14 else 96, sub=(p[1] if len(p) > 1 and p[1] else None)))
    elif k == "i":
        sc.add(Icon(IC(p[0]), (960, 560), t0, t1, size=360, label=(p[1] if len(p) > 1 and p[1] else None)), "pop")
    elif k in ("ii", "iii"):
        n = len(p) // 2; xs = [660, 1260] if n == 2 else [520, 960, 1400]
        for j in range(n):
            sc.add(Icon(IC(p[2 * j]), (xs[j], 560), t0 + j * 0.35, t1, size=300 if n == 2 else 260, label=(p[2 * j + 1] or None)), "pop")
    elif k == "cal":
        if len(p[1]) <= 6:
            sc.add(Calendar((960, 560), 320, [(t0, p[0], p[1])], t0, t1), "paper")
        else:
            sc.add(Pill(p[0], (960, 400), t0, t1, size=44, accent=True))
            sc.add(Big(p[1], (960, 560), t0 + 0.2, t1, size=(130 if len(p[1]) <= 14 else 100)))
    elif k == "clock":
        hh = int(p[0])
        sc.add(ClockFace((960, 520), 220, t0, t1, start=hh - 0.4, speed=0.08, label=(p[1] if len(p) > 1 else "")), "pop")
    elif k == "card":
        sc.add(Img(label_card(p[1:], 860, title=p[0], seed=i), (960, 570), t0, t1, anim="drop", rot=-2 + (i % 3)), "paper")
    elif k == "doc":
        sc.add(Img(doc_typed(760, 540, p[0], p[1:], seed=i), (960, 570), t0, t1, anim="drop", rot=-2), "paper")
    elif k == "news":
        sc.add(Img(newspaper(720, 600, p[0], p[1], p[2], p[3], seed=i), (960, 580), t0, t1, anim="drop", rot=-3), "paper")
    elif k == "map":
        pins = p[0].split(","); route = p[1].split(">") if len(p) > 1 and p[1] else []
        ship = p[2] if len(p) > 2 and p[2] else None
        sc.add(Img(atl_img(pins, route, 1400, 620, ship_at=ship), (890, 560), t0, t1, anim="drop", rot=0), "paper")
    elif k == "map":
        cen, ppd = p[0], min(200.0, float(p[1]) * 4); pins = p[2].split(",") if len(p) > 2 and p[2] else [cen]
        if len(pins) > 1:
            ll = [WPL[q] for q in pins]; lo0, lo1 = min(x for x, y in ll), max(x for x, y in ll); la0, la1 = min(y for x, y in ll), max(y for x, y in ll)
            cen = ((lo0 + lo1) / 2, (la0 + la1) / 2); ppd = min(ppd, 1100 / max(0.3, lo1 - lo0), 420 / max(0.3, la1 - la0))
        routes = []
        if len(p) > 3:
            pts = p[3].split(">")
            ic_ = p[4] if len(p) > 4 else "person"
            routes = [dict(pts=[pts[j], pts[j + 1]], t=t0 + 0.6 + 0.8 * j, d=1.0, icon=ic_, color=RED) for j in range(len(pts) - 1)]
        sc.add(WorldMap(MAPB, [(t0, cen, ppd * 0.8), (t1 or a + dur, cen, ppd)], t0, t1,
                        pins=[dict(at=q, label=q.upper(), t=t0 + 0.3 + 0.2 * j, side=("l" if j % 2 else "r"), color=(RED if j == 0 else GOLD)) for j, q in enumerate(pins)],
                        routes=routes, title=MT))
    elif k == "check":
        n = int(p[0])
        L = {1: ("", []), 2: ("Un sistema in tutti gli uffici postali", "terminal100"), 3: ("Ammanchi solo sullo schermo", "short100"), 4: ("Titolari che pagano o finiscono sotto accusa", "pay100"),
             5: ("Quasi 1.000 perseguiti in 16 anni", "gavel"), 6: ("", []), 7: ("2019: il giudice Fraser, «sistema non solido»", "bug100"), 8: ("2021: 39 condanne annullate in appello", "quashed100"),
             9: ("2024: una serie TV e una legge in blocco", "law100"), 11: ("Un dato non è una verità", "short100"), 12: ("Chi è accusato deve vedere le prove", "files100"),
             13: ("«Sei l'unico»? Chiediti se è vero", "helpline100"), 14: ("Il giornalismo paziente conta", "cw100"), 15: ("Anche un'istituzione può sbagliare", "po100"), 16: ("Conserva copie e ricevute", "receipt100"),
             21: ("≈ 1.000 perseguiti tra 1999 e 2015", "gavel"), 22: ("2019: Horizon «non solido»", "bug100"), 23: ("2021: 39 condanne annullate", "quashed100"), 24: ("2024: annullamento per legge", "law100"),
             25: ("Risarcimenti oltre 1,5 miliardi di sterline", "comp100"), 26: ("Indagine aperta, nessun incriminato", "police100")}
        if n in (1, 6): base = n; seq = []
        else:
            base = (1 if n <= 5 else 6 if n <= 9 else 10 if n <= 16 else 20); seq = [j for j in range(base + 1, n + 1) if j in L]
        if seq:
            sc.add(Check([(t0 - 5 if j < n else t0 + 0.2, f"{m + 1}. {L[j][0]}") for m, j in enumerate(seq)][-5:], (200, 260), t0, t1, size=38, width=1140))
            sc.add(Icon(IC(L[n][1]), (1640, 560), t0 + 0.5, t1, size=260, label=None), "pop")
        else:
            sc.add(Text("Il *punto*", (960, 430), t0, t1, size=110, anchor="ma", align="m"))
            sc.add(Pill("PER CHI CI HA APPENA RAGGIUNTO", (960, 640), t0 + 0.3, t1, size=44, accent=True))
    elif k == "chk":
        key, n = p[0], int(p[1])
        L = {"A": ["Un titolare del Galles che non paga", "Tre titolari accusati o rovinati", "Un'azienda pubblica che accusa da sola", "Un fornitore informatico e un giudice"],
             "C": ["555 titolari fanno causa insieme", "Prima sentenza vinta: il contratto", "Respinta la richiesta di ritiro del giudice", "Accordo da 57,75 milioni: ai titolari poco"],
             "F": ["Risarcimenti oltre 1,5 miliardi di sterline", "Un'inchiesta con 298 testimoni", "L'accesso a distanza ai conti", "Il fornitore chiede scusa ai parlamentari", "19 raccomandazioni"]}[key]
        ics = {"A": ["person51", "short100", "po100", "bug100"], "C": ["jfsa100", "contract100", "gavel", "cash100"], "F": ["comp100", "inquiry100", "remote100", "mp100", "report100"]}[key]
        if n == 1:
            sc.add(Text("Il *punto*", (960, 430), t0, t1, size=110, anchor="ma", align="m"))
            sc.add(Pill("PER CHI CI HA APPENA RAGGIUNTO", (960, 640), t0 + 0.3, t1, size=44, accent=True))
        else:
            m = n - 1
            sc.add(Check([(t0 - 5 if j < m - 1 else t0 + 0.2, f"{j + 1}. {L[j]}") for j in range(m)], (200, 260), t0, t1, size=38, width=1140))
            sc.add(Icon(IC(ics[m - 1]), (1640, 560), t0 + 0.5, t1, size=260, label=None), "pop")
    elif k == "room":
        sc.add(Img(room102_img(int(arg)), (890, 570), t0, t1, anim="drop", rot=0), "paper")
    elif k == "route":
        sc.add(Img(route102_img(int(arg)), (890, 570), t0, t1, anim="drop", rot=0), "paper")
    elif k == "lmap2":
        q = arg.split(",")
        sc.add(Img(atl_img(q, [], 1400, 620, bbox=(5.5, 19.5, 36.0, 47.5)), (890, 560), t0, t1, anim="drop", rot=0), "paper")
    elif k in ("rc", "ls", "vd"):
        if k == "rc":
            key, n = p[0], int(p[1])
            L = {"A": ["1701: nasce in Prussia", "1716: dono allo zar Pietro", "1717: arriva in Russia, in casse"],
                 "B": ["1941: smontata in 36 ore", "Esposta nel castello di Königsberg", "Di nuovo in cassa, 1943-44", "12/1/1945: ultima notizia certa"],
                 "C": ["Aprile 1945: la città cade", "1946: resti di 3 mosaici", "Commissione sovietica: «bruciata»", "Altri: nascosta o affondata"],
                 "D": ["1997: un mosaico a Brema", "2000: torna in Russia", "1979-2003: la copia", "L'originale non si trova"]}[key]
            ics = {"A": ["berlin102", "gift102", "crates102"], "B": ["crack102", "castle102", "crates102", "letter102"], "C": ["ruins102", "mosaic102", "castle102", "wreck102"], "D": ["mosaic102", "return102", "workshop102", "question102"]}[key]
            title = "Il *punto*"
        elif k == "ls":
            n = int(arg) + 1
            L = ["Documentare salva", "In guerra l'arte diventa bottino", "Il mercato tradisce chi nasconde", "I materiali fragili non perdonano", "Una leggenda non è una prova"]
            ics = ["photo102", "crates102", "sale102", "crack102", "question102"]; title = "La *lezione*"
        else:
            n = int(arg)
            L = ["1701-1716: dalla Prussia allo zar", "1755: Carskoe Selo, 6 t d'ambra", "1941: smontata in 36 ore", "1945: sparisce a Königsberg", "1997: un mosaico a Brema", "2003: una copia da 11 mln $"]
            ics = ["gift102", "palace102", "crates102", "question102", "mosaic102", "workshop102"]; title = "Il *verdetto*"
        if n == 1:
            sc.add(Text(title, (960, 430), t0, t1, size=110, anchor="ma", align="m"))
            sc.add(Pill("PER CHI CI HA APPENA RAGGIUNTO" if k == "rc" else ("IN CINQUE PUNTI" if k == "ls" else "IN SEI PUNTI"), (960, 640), t0 + 0.3, t1, size=44, accent=True))
        else:
            m = n - 1
            sc.add(Check([(t0 - 5 if j < m - 1 else t0 + 0.2, f"{j + 1}. {L[j]}") for j in range(m)][-5:], (200, 260), t0, t1, size=38, width=1140))
            sc.add(Icon(IC(ics[m - 1]), (1640, 560), t0 + 0.5, t1, size=260, label=None), "pop")
    elif k == "board":
        sc.add(board_el(int(p[0]), t0, t1))
    elif k == "crowd":
        sc.add(Crowd((200, 420, 1720, 860), 26, t0, t1, s=0.42, seed=i))
    elif k == "tl":
        evs = [e.split("|") for e in arg.split(";")]
        sc.add(Timeline(300, 1620, 600, [dict(top=e[0], bottom=e[1], t=t0 + 0.3 + 0.6 * j, hl=(j == len(evs) - 1)) for j, e in enumerate(evs)], t0, t1, size=46))
    elif k == "court":
        sc.add(Icon("gavel", (960, 470), t0, t1, size=380, label=arg), "pop")
        sc.add(Figure([(t0, 1420, FY)], t0 + 0.3, t1, kind="judge", s=0.9, flip=-1), "pop")
    elif k == "bars":
        vals = [(p[2 * j], float(p[2 * j + 1])) for j in range(len(p) // 2)]; mx = max(v for _, v in vals)
        gap = 150 if len(vals) <= 3 else 120
        for j, (lab, v) in enumerate(vals):
            y = 420 + j * gap
            sc.add(Text(lab, (300, y - 40), t0 + 0.2 * j, t1, size=40, fnt=OSW, color=GOLD))
            sc.add(Bar(300, y + 20, 1300, 60, [(t0 + 0.2 * j, 0.0), (t0 + 0.2 * j + 0.8, v / mx)], t0 + 0.2 * j, t1, color=(RED if j == len(vals) - 1 else (90, 110, 160))))
            sc.add(Text((f"{v:,.0f}".replace(",", ".") if float(v).is_integer() else f"{v:.1f}".replace(".", ",")), (1660, y + 20), t0 + 0.2 * j + 0.8, t1, size=56, fnt=OSW, color=WHITE, anchor="lm"))
        sc.add(Text("schema semplificato · proporzioni indicative", (960, 860), t0, t1, size=24, fnt=COURR, color=GREY, anchor="mm"))
    elif k == "flow":
        q = arg.split(">")
        if len(q) == 2:
            sc.add(Pill(q[0], (480, 560), t0, t1, size=44))
            sc.add(Arrow((820, 560), (980, 560), t0 + 0.3, t1, color=RED))
            sc.add(Pill(q[1], (1320, 560), t0 + 0.7, t1, size=44, accent=True))
        else:
            for j, x in enumerate((330, 860, 1430)):
                sc.add(Pill(q[j], (x, 560), t0 + 0.6 * j, t1, size=40, accent=(j == 2)))
            for j, (x0_, x1_) in enumerate(((545, 690), (1020, 1190))):
                sc.add(Arrow((x0_, 560), (x1_, 560), t0 + 0.3 + 0.6 * j, t1, color=RED))
    elif k == "lmap":
        pins = p[0].split(","); route = p[1].split(">") if len(p) > 1 and p[1] else []
        sc.add(Img(lmap_img(pins, route), (960, 560), t0, t1, anim="drop", rot=0), "paper")
    elif k == "cover":
        sc.add(Img(room102_img(4), (890, 570), t0, t1, anim="drop", rot=0), "paper")
        sc.add(Stamp("CASO 102", (1500, 300), t0 + 0.6, t1, size=70, rot=-12))
    elif k == "branch":
        sc.add(Img(branch100_img(int(arg)), (890, 570), t0, t1, anim="drop", rot=0), "paper")
    elif k == "count":
        sc.add(Img(count100_img(int(arg)), (890, 570), t0, t1, anim="drop", rot=0), "paper")
    elif k == "quote":
        nl = p[0].count("\n")
        sc.add(Text(p[0], (960, 380 if nl >= 2 else 420), t0, t1, size=(72 if nl >= 2 else 80), anchor="ma", align="m"))
        sc.add(Pill(p[1], (960, 760 if nl >= 2 else 700), t0 + 0.4, t1, size=40, accent=True))
    elif k == "map2":
        q = re.split(r"[>,]", arg)
        sc.add(Img(lmap_img(q, (q if ">" in arg else [])), (890, 560), t0, t1, anim="drop", rot=0), "paper")
    elif k == "set":
        set_el(sc, int(arg), t0, t1)
    elif k == "subscribe":
        sc.add(Img(wordmark(120), (960, 470), t0, t1, anim="pop", shadow=False), "hit")
        sc.add(Pill("OGNI GIORNO UN NUOVO CASO", (960, 640), t0 + 0.4, t1, size=50, accent=True))
    elif k == "fp":
        sc.add(Img(fingerprint_img(420, seed=i, color=(200, 60, 40)), (960, 560), t0, t1, anim="pop"), "pop")
        sc.add(Pill("IMPRONTE DIGITALI · SCHEMA", (960, 820), t0 + 0.3, t1, size=36))
    elif k == "fig":
        lab_ = (p[1] if len(p) > 1 and p[1] else None)
        if lab_:
            lab_ = lab_.replace(" · SAGOMA", "")
            if len(lab_) > 14: lab_ = lab_.split()[-1]
        fx_ = min(1720, 1900 - 13 * len(lab_ or "") - 30)
        sc.add(Figure(walk([(fx_ + 60, FY), (fx_, FY)], t0, 300), t0, t1, kind=p[0], s=1.0, label=lab_, flip=-1), "pop")
    else:
        raise ValueError(cmd)

def lmap_img(pins, route):
    W_, H_ = 1400, 620
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    los = [WPL[q][0] for q in pins]; las = [WPL[q][1] for q in pins]
    cx, cy = (min(los) + max(los)) / 2, (min(las) + max(las)) / 2
    k = math.cos(math.radians(cy))
    span_x = max(0.03, (max(los) - min(los)) * k * 1.5 + 0.012); span_y = max(0.02, (max(las) - min(las)) * 1.5 + 0.008)
    sc_ = min((W_ - 200) / span_x, (H_ - 160) / span_y)
    def P(q):
        lo, la = WPL[q]; return (W_ / 2 + (lo - cx) * k * sc_, H_ / 2 - (la - cy) * sc_)
    for gx in range(0, W_, 70): d.line([(gx, 0), (gx, H_)], fill=(38, 43, 50, 255))
    for gy in range(0, H_, 70): d.line([(0, gy), (W_, gy)], fill=(38, 43, 50, 255))
    km = 0.5 if span_x * 111 < 6 else 10 if span_x * 111 < 80 else (50 if span_x * 111 < 600 else (500 if span_x * 111 < 3000 else 1000)); px = km / 111 * sc_
    d.line([(40, H_ - 40), (40 + px, H_ - 40)], fill=(200, 190, 170, 255), width=4)
    d.text((40, H_ - 48), (f"{km} km circa" if km >= 1 else "500 m circa"), font=font(COURR, 22), fill=(200, 190, 170, 255), anchor="ls")
    f = font(OSW, 34, 700); fs = font(COURR, 22)
    if len(route) > 1:
        for a_, b_ in zip(route, route[1:]):
            d.line([P(a_), P(b_)], fill=RED + (255,), width=6)
    placed = []
    for j, q in enumerate(pins):
        x, y = P(q)
        d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=((200, 50, 40, 255) if j == 0 else (230, 190, 60, 255)), outline=(20, 18, 16, 255), width=3)
        lab = q.upper(); tw = d.textlength(lab, font=f)
        cands = [(x + 18, y - 20), (x - 18 - tw, y - 20), (x + 18, y - 58), (x - 18 - tw, y - 58), (x + 18, y + 14), (x - 18 - tw, y + 14)]
        for (lx, ly) in cands:
            box = (lx - 4, ly, lx + tw + 4, ly + 40)
            if all(box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3] for b in placed) and 0 < lx and lx + tw < W_: break
        placed.append(box)
        d.rectangle(box, fill=(20, 18, 16, 220)); d.text((lx, ly + 2), lab, font=f, fill=WHITE + (255,))
    d.text((W_ - 20, H_ - 16), "schema di posizione · non in scala · luoghi approssimati", font=fs, fill=(170, 160, 140, 255), anchor="rs")
    d.text((20, 16), "SCHEMA", font=font(OSW, 30, 700), fill=GOLD + (255,), anchor="la")
    return im

SETS = {
 0: ("LA FILIALE E IL SISTEMA · SCHEMA", [("po100", 560, 250, ""), ("terminal100", 1000, 260, ""), ("server100", 1420, 240, "")], "none"),
}

def sec96_img(n, W_=1400, H_=640):
    """scenografia principale: il buco di Whitney, registro che si riempie (schema, cifre secondo le fonti citate)"""
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    fo = font(OSW, 34, 700); fs = font(COURR, 22); fb = font(OSW, 42, 700)
    GL = (226, 182, 60, 255); PA = (236, 226, 200, 255); RR = (200, 50, 40, 255); DIM = (150, 140, 120, 255)
    d.rectangle([40, 70, 900, 600], fill=(236, 226, 200, 255), outline=(20, 18, 16, 255), width=3)
    d.text((470, 105), "TITOLI AFFIDATI A WHITNEY · USATI COME GARANZIA", font=font(OSW, 30, 700), fill=(24, 22, 20, 255), anchor="mm")
    d.line([(60, 135), (880, 135)], fill=(24, 22, 20, 255), width=3)
    rows = [(2, "CIRCOLO DELLO YACHT (TESORIERE)", "~150.000 $"), (3, "EREDITÀ DEL SUOCERO", "800.000 $ (WIKIPEDIA)"), (4, "FONDO PER LE FAMIGLIE DEI SOCI", "~1 MILIONE $"), (5, "NOV. 1937: IL FRATELLO COPRE IL FONDO", "PRESTITO")]
    for j, (k, a_, b_) in enumerate(rows):
        if n < k: continue
        y = 190 + j * 85; col = (200, 50, 40, 255) if k == n else (24, 22, 20, 255)
        d.text((70, y), f"{j + 1}. {a_}", font=fo, fill=col, anchor="lm"); d.text((880, y), b_, font=fo, fill=col, anchor="rm")
        d.line([(70, y + 36), (880, y + 36)], fill=(180, 170, 150, 255), width=1)
    # colonna destra: i debiti
    d.rectangle([940, 70, 1360, 600], fill=(20, 18, 16, 255), outline=GL, width=3)
    d.text((1150, 110), "I DEBITI", font=fb, fill=GL, anchor="mm")
    d.text((1150, 200), "27 MLN $", font=font(OSW, 80, 700), fill=PA, anchor="mm")
    d.text((1150, 262), "PRESI IN PRESTITO IN 4 MESI", font=font(OSW, 26, 700), fill=DIM, anchor="mm")
    d.text((1150, 296), "(NYT 1938 · MONEYWEEK)", font=fs, fill=DIM, anchor="mm")
    hole = min(1.0, 0.25 + 0.15 * n)
    d.rectangle([990, 340, 1310, 560], outline=DIM, width=2)
    d.rectangle([990, 560 - int(220 * hole), 1310, 560], fill=(120, 30, 26, 255))
    d.text((1150, 450), "IL BUCO", font=fb, fill=PA, anchor="mm")
    if n >= 6:
        st = stamp_img("8/3/1938 · SOSPESO", size=44, rot=-6); im.alpha_composite(st, (480, 500))
    d.text((20, 20), "IL BUCO DI WHITNEY · SCHEMA", font=font(OSW, 28, 700), fill=GL, anchor="la")
    d.text((W_ - 20, H_ - 16), "schema semplificato · proporzioni indicative · cifre secondo le fonti citate", font=fs, fill=(170, 160, 140, 255), anchor="rs")
    return im

def fl96_img(n, W_=1400, H_=640):
    """scenografia del giovedì nero: la sala delle contrattazioni come pianta semplificata (non in scala)"""
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    fo = font(OSW, 30, 700); fs = font(COURR, 22)
    GL = (226, 182, 60, 255); PA = (236, 226, 200, 255); RR = (200, 50, 40, 255)
    d.rectangle([80, 90, 1320, 560], fill=(70, 60, 50, 255), outline=(20, 18, 16, 255), width=4)
    d.text((700, 70), "LA SALA DELLE CONTRATTAZIONI", font=font(OSW, 34, 700), fill=PA, anchor="mm")
    posts = {"STEEL": (700, 260), "A": (330, 260), "B": (1070, 260), "C": (330, 450), "D": (1070, 450)}
    import random
    rnd = random.Random(7)
    if n in (1, 2, 3, 4, 5):
        for _ in range(70 if n == 1 else 45):
            x, y = rnd.randint(110, 1290), rnd.randint(120, 540)
            d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(150, 140, 130, 255))
    door = (700, 560)
    col = lambda k: RR if k == n else GL
    if n >= 2: d.line([door, (700, 360)], fill=col(2), width=7)
    if n >= 3: d.line([(700, 360), (700, 318)], fill=col(3), width=7)
    if n >= 5:
        for k in ("A", "B"):
            x, y = posts[k]; d.line([(700, 260), (x, y)], fill=col(5), width=5)
    for k, (x, y) in posts.items():
        hl = (k == "STEEL")
        d.ellipse([x - 55, y - 55, x + 55, y + 55], fill=((150, 110, 60, 255) if hl else (110, 96, 80, 255)), outline=(20, 18, 16, 255), width=3)
        d.text((x, y), ("U.S. STEEL" if hl else "AZIONI"), font=font(OSW, 24 if hl else 22, 700), fill=PA, anchor="mm")
    d.rectangle([660, 552, 740, 568], fill=GL); d.text((700, 590), "INGRESSO", font=fo, fill=PA, anchor="mm")
    if n == 1:
        d.rectangle([420, 355, 980, 405], fill=(20, 18, 16, 230))
        d.text((700, 380), "1 · IL CAOS: TUTTI VENDONO", font=font(OSW, 40, 700), fill=RR, anchor="mm")
    if n >= 2:
        d.text((725, 480), "2 · WHITNEY ENTRA", font=fo, fill=col(2), anchor="lm")
    if n >= 3:
        d.text((780, 345), "3 · AL BANCO DELL'ACCIAIO", font=fo, fill=col(3), anchor="lm")
    if n >= 4:
        d.rectangle([590, 118, 810, 174], fill=(20, 18, 16, 255), outline=col(4), width=3)
        d.text((700, 146), "4 · OFFERTA 205 $", font=fo, fill=col(4), anchor="mm")
    if n >= 5:
        d.text((330, 170), "5 · ALTRE OFFERTE", font=fo, fill=col(5), anchor="mm")
    if n >= 6:
        d.rectangle([860, 500, 1300, 548], fill=(20, 18, 16, 230))
        d.text((1080, 524), "6 · LA CADUTA SI FERMA (PER UN GIORNO)", font=font(OSW, 26, 700), fill=RR, anchor="mm")
    d.text((20, 20), "NEW YORK · 24 OTTOBRE 1929 · SCHEMA", font=font(OSW, 28, 700), fill=GL, anchor="la")
    d.text((W_ - 20, H_ - 16), "pianta semplificata · non in scala · posizioni indicative", font=fs, fill=(170, 160, 140, 255), anchor="rs")
    return im

def set_el(sc, n, t0, t1):
    """SCENOGRAFIE RICORRENTI"""
    title, items, fig = SETS[n]
    sc.add(Pill(title, (960, 300), t0, t1, size=40))
    k = 0
    for (ic, x, sz, lab) in items:
        if ic == "crowd":
            sc.add(Crowd((780, 470, 1220, 760), 10, t0, t1, s=0.4, seed=n)); k += 1; continue
        sc.add(Icon(IC(ic), (x, 560), t0 + 0.3 * k, t1, size=sz, label=(lab or None)), "pop"); k += 1
    if fig == "none":
        pass
    elif fig == "judge":
        sc.add(Figure([(t0, 1720, FY)], t0 + 0.3, t1, kind="judge", s=0.8, flip=-1), "pop")
    else:
        sc.add(Figure(walk([(1800, FY), (1660, FY)], t0, 160), t0, t1, kind=fig, s=0.8, flip=-1), "pop")
    sc.add(Text("schema · luoghi, oggetti e persone come sagome stilizzate, non in scala · ricostruzione", (960, 892), t0, t1, size=24, fnt=COURR, color=GREY, anchor="mm"))

def build(i, dur, a, words):
    used = {}
    def T(p, n=None):
        cs = lambda s: re.sub(r"[^\w']", "", s.lower())
        el = lambda s: re.sub(r"^\w*'", "", cs(s))
        parts = lambda s: [cs(s)] + [el(x) for x in s.split()] + [cs(x) for x in s.split()]
        q = cs(p)
        hits = [w for w in words if q in parts(w[0])] or [w for w in words if el(p) in parts(w[0])] or [w for w in words if any(x.startswith(el(p)) for x in parts(w[0]))]
        if n is None:
            n = used.get(p, 0); used[p] = n + 1
        if hits: return a + hits[min(n, len(hits) - 1)][1]
        return None
    sc = Scene(dur)
    h = SCENES_H[i][0]
    start = a
    if FIRST.get(h) == i and h > 0:
        num = f"{h:02d}" if h < LASTCH else None
        sc.add(Chapter(num, CHT[h], a, a + 2.4)); start = a + 2.5
    beats = []
    for w, cmd in V.get(i, []):
        t = T(w); t = (a + 0.5 if t is None else t - 0.25)
        beats.append((max(start, t), cmd))
    beats.sort(key=lambda b: b[0])
    st = [b for b in beats if b[1].split(":")[0] not in ("t", "stamp", "fig")]
    if st and st[0][0] > start:
        st[0] = (start, st[0][1])
    for j, (t, cmd) in enumerate(st):
        t1 = st[j + 1][0] - 0.05 if j + 1 < len(st) else None
        stage(sc, cmd, t, t1, a, dur, i)
    for t, cmd in beats:
        k, _, arg = cmd.partition(":")
        nxt = [b for b in st if b[0] > t + 0.3]
        t1 = nxt[0][0] - 0.05 if nxt else None
        if k == "t":
            nt = [b[0] for b in beats if b[1].startswith("t:") and b[0] > t]
            sc.add(Pill(arg, (960, 205), t, (nt[0] if nt else None), size=42, accent=True))
        elif k == "stamp":
            act = [b for b in st if b[0] <= t + 0.05]
            if act and act[-1][1].split(":")[0] in ("room", "route", "rc", "ls", "vd", "quote", "branch", "count", "cover", "quote", "card", "board", "check", "chk", "news", "doc", "map", "lmap", "bars", "tl"): continue
            ns = [b[0] for b in beats if b[0] > t + 0.3 and b[1].split(":")[0] == "stamp"]
            if ns: t1 = min([x for x in [t1, ns[0] - 0.05] if x is not None])
            sc.add(Stamp(arg, (1380, 320), t, t1, size=(96 if len(arg) <= 16 else int(96 * 16 / len(arg))), rot=-9))
        elif k == "fig":
            nf = [b[0] for b in beats if b[0] > t + 0.3 and b[1].split(":")[0] in ("fig",)]
            tf = min([x for x in [t1] + [q - 0.05 for q in nf] if x is not None], default=None)
            stage(sc, cmd, t, tf, a, dur, i)
    for w in words:
        if w[0].lower().startswith("iscrivit"):
            sc.add(SubBell((1480, 835), a + w[1] - 0.1, 4.0), "pop"); break
    sc.footer = F[h] + " · documenti e schemi ricostruiti"
    return sc

def thumbnail(path="thumbnail.jpg"):
    configure(1920, 1080, 30)
    bg = make_bg(102).convert("RGBA"); lay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    im = rich_img("La stanza\n*sparita*", SERIF, 190, color=WHITE, lh=1.05)
    place(lay, im, (90, 230), "la")
    d.rectangle([1160, 90, 1830, 860], fill=(20, 18, 16, 255))
    ni = spic102("panel102", 330); place(lay, ni, (1495, 300), "mm")
    d.text((1495, 590), "6 T", font=font(OSW, 230, 700), fill=(240, 170, 60, 255), anchor="mm")
    d.text((1495, 770), "D'AMBRA", font=font(OSW, 96, 700), fill=(236, 226, 200, 255), anchor="mm")
    st2 = stamp_img("CASO 102", size=60, rot=-8); place(lay, st2, (1760, 100), "mm")
    f = font(OSW, 66, 700); s_ = "DAL 1945"; tw = tl(d, s_, f)
    d.rectangle([90, 860, 90 + tw + 60, 965], fill=(230, 190, 40, 255))
    d.text((120, 912), s_, font=f, fill=(20, 18, 16, 255), anchor="lm")
    place(lay, wordmark(70), (90, 1035), "lm")
    out = Image.alpha_composite(bg, lay).convert("RGB"); out.save(path, quality=92)
    out.resize((320, 180), Image.LANCZOS).save("thumb_small.jpg", quality=90)
