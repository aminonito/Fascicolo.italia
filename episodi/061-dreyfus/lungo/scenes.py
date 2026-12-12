import sys, os, re, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "engine"))
from fi import *
from fx import *
from g61 import *
import g61, g60, fx
from script import SCENES_H, CH

W, H = 1920, 1080
FY = 870
MAPB = (160, 250, 1760, 880)
RBOX = (260, 240, 1660, 860)
MT = "mappa: Natural Earth · schema non in scala"

FTC = "famous-trials.com (D. Linder)"; US = "USHMM"; HC = "History.com"; GT = "Georgetown (cronologia Guieu)"; MX = "marxists.org (cronologia Reinach)"
PN = "Penn Libraries"; EB = "EBSCO"; LA = "Larousse"; LH = "Archivi di Le Havre"; JE = "Jewish Encyclopedia (1906)"; BP = "bpb.de"; WP = "Wikipedia (A. Panizzardi)"; CTX = "contesto: Treccani, Britannica"
F = {0: "Fonti: " + " · ".join([FTC, US, HC, JE]),
     1: "Fonti: " + " · ".join([CTX, FTC, GT, MX, US]),
     2: "Fonti: " + " · ".join([FTC, US, PN, EB, LA, WP, JE]),
     3: "Fonti: " + " · ".join([FTC, EB, BP, LA, MX, PN, GT]),
     4: "Fonti: " + " · ".join([FTC, BP, GT, MX, US, EB]),
     5: "Fonti: " + " · ".join([FTC, GT, JE, MX, BP, LA]),
     6: "Fonti: " + " · ".join([FTC, US, BP, HC, GT, MX]),
     7: "Fonti: " + " · ".join([FTC, GT, MX, PN, LH]),
     8: "Fonti: " + " · ".join([FTC, MX, GT, LA, PN, HC, LH]),
     9: "Fonti: " + " · ".join([GT, LA, EB, MX, PN, US, JE, HC]),
     10: "Fonti: " + " · ".join([GT, MX, LA, JE, FTC, PN]),
     11: "Fonti: " + " · ".join([FTC, BP, GT, MX, PN, US, JE, LH]),
     12: "Fonti: " + " · ".join([FTC, GT, MX, PN, US, EB, LA]),
     13: "Fonti: " + " · ".join([FTC, US, JE, GT, "Costituzione italiana, art. 111"]),
     14: "Fonti: tutte in descrizione · ricostruzione a scopo divulgativo"}

CHT = {1: "La Francia\ndel *1894*", 2: "I *protagonisti*", 3: "Il foglio\nnel *cestino*", 4: "L'*arresto*", 5: "Il processo\n*segreto*", 6: "La *degradazione*",
       7: "L'isola\ndel *Diavolo*", 8: "La scoperta\ndi *Picquart*", 9: "*J'accuse*", 10: "Il falso\n*crolla*", 11: "*Rennes*", 12: "La *riabilitazione*", 13: "Domande aperte\ne *lezione*", 14: "Il *verdetto*"}
LASTCH = 14

FIRST = {}
for k, (h, _) in enumerate(SCENES_H):
    FIRST.setdefault(h, k)

BOARD = [("ALFRED DREYFUS", "capitano d'artiglieria", "x"), ("LUCIE DREYFUS", "la moglie", "x"), ("M. VON SCHWARTZKOPPEN", "addetto militare tedesco", "x"), ("A. PANIZZARDI", "addetto militare italiano", "x"), ("MAGG. HENRY", "controspionaggio", "x"), ("PICQUART", "capo del controspionaggio dal 1895", "x"), ("F. W. ESTERHAZY", "maggiore · assolto nel 1898", "x"), ("ÉMILE ZOLA", "scrittore", "x")]
BXY = [(330, 410), (760, 400), (1190, 410), (1600, 400), (330, 720), (760, 725), (1190, 715), (1600, 725)]

def board_el(n, t0, t1):
    nodes = {}
    for j in range(n + 1):
        nm, role, kind = BOARD[j]
        nodes[f"n{j}"] = dict(xy=BXY[j], name=nm, role=role, t=t0 + (0.2 if j == n else -5), rot=(-3 + 2 * (j % 3)))
    pairs = [(1, 0), (2, 0), (3, 2), (4, 0), (5, 4), (6, 2), (7, 0)]
    links = [(f"n{p}", f"n{q}", t0 - 5 if max(p, q) < n else t0 + 0.6) for p, q in pairs if max(p, q) <= n]
    return Board(nodes, links, t0, t1, cw=250)

from data import SC
V = {i: b for i, (_, _, b) in enumerate(SC)}

def walk(pts, t0, speed=260):
    keys = [(t0, pts[0][0], pts[0][1])]; t = t0
    for p, q in zip(pts, pts[1:]):
        t += math.dist(p, q) / speed; keys.append((t, q[0], q[1]))
    return keys

ALIAS = {"register": "notebook46", "man": "person51", "suit": "person51b", "medal": "medal0", "handshake": "shake", "money": "coin"}
def IC(n): return ALIAS.get(n, n)


def stage(sc, cmd, t0, t1, a, dur, i):
    h = SCENES_H[i][0]
    k, _, arg = cmd.partition(":"); p = arg.split("|") if arg else []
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
        pins = p[2].split(",") if len(p) > 2 and p[2] else [p[0]]
        route = p[3].split(">") if len(p) > 3 else []
        sc.add(Img(lmap_img(pins, route), (960, 560), t0, t1, anim="drop", rot=0), "paper")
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
        if n in (1, 3, 4):
            items = ["Set. 1894: il foglio nel cestino", "15 ott. 1894: Dreyfus arrestato", "22 dic. 1894: condanna a porte chiuse", "5 gen. 1895: la degradazione", "1895-1899: l'Isola del Diavolo", "1896: Picquart trova Esterhazy", "1898: J'accuse e il falso Henry"]
            k_ = {1: 2, 3: 5, 4: 7}[n]
            sc.add(Check([(t0 - 5 if j < k_ - 2 else t0 + 0.2 + 0.4 * (j - k_ + 2), f"{j + 1}. {items[j]}") for j in range(k_)], (260, 260), t0, t1, size=38, width=900))
            sc.add(Icon(["basket", "handcuffs", "court", "sword_broken", "island", "petitbleu", "jaccuse"][k_ - 1], (1500, 560), t0 + 0.5, t1, size=320, label=None), "pop")
        elif n == 5:
            items = ["Alti ufficiali dello stato maggiore", "Chi ha condotto l'indagine", "I periti calligrafi", "Il ministero della guerra", "E indica Esterhazy"]
            sc.add(Check([(t0 + 0.5 * j, f"{j + 1}. {items[j]}") for j in range(5)], (280, 300), t0, t1, size=42, width=880))
            sc.add(Icon("jaccuse", (1480, 560), t0 + 0.5, t1, size=330, label="J'ACCUSE · RICOSTRUZIONE"), "pop")
        elif n == 6:
            items = ["Il bordereau: 24, 25, 26 o 27 settembre", "La dettatura: 13 o 15 ottobre", "L'arrivo: marzo o aprile 1895", "La Legion d'onore: 21 o 22 luglio"]
            sc.add(Pill("LE DATE CHE NON COINCIDONO", (960, 230), t0, t1, size=40, accent=True))
            sc.add(Check([(t0 + 0.5 * j, f"{j + 1}. {items[j]}") for j in range(4)], (260, 320), t0, t1, size=40, width=920))
            sc.add(Icon("calendar", (1500, 560), t0 + 0.5, t1, size=300, label=None), "pop")
        elif n == 9:
            items = ["Quali sono le prove?", "La difesa le ha viste?", "Chi le ha prodotte aveva un interesse?"]
            sc.add(Check([(t0 + 0.8 * j, f"{j + 1}. {items[j]}") for j in range(3)], (280, 330), t0, t1, size=46, width=880))
            sc.add(Icon("magnifier", (1480, 560), t0 + 0.5, t1, size=320, label="IL METODO"), "pop")
        else:
            k_ = n - 10
            items = ["Il bordereau è esistito", "Condannato con un fascicolo segreto", "Oltre 4 anni sull'isola da innocente", "La prova chiave: un falso di Henry", "Esterhazy: autore per gli storici, assolto", "1906: innocente, quasi 12 anni dopo"]
            sc.add(Check([(t0 - 5 if j < k_ - 1 else t0 + 0.2, f"{j + 1}. {items[j]}") for j in range(k_)], (240, 270), t0, t1, size=38, width=960))
            ics = ["bordereau", "dossier_secret", "island", "letter", "gavel", "legion"]
            sc.add(Icon(ics[k_ - 1], (1540, 560), t0 + 0.5, t1, size=300, label=None), "pop")
    elif k == "board":
        sc.add(board_el(int(p[0]), t0, t1))
    elif k == "crowd":
        sc.add(Crowd((200, 420, 1720, 860), 26, t0, t1, s=0.42, seed=i))
    elif k == "tl":
        evs = [e.split("|") for e in arg.split(";")]
        sc.add(Timeline(300, 1620, 600, [dict(top=e[0], bottom=e[1], t=t0 + 0.3 + 0.6 * j, hl=(j == len(evs) - 1)) for j, e in enumerate(evs)], t0, t1, size=46))
    elif k == "court":
        sc.add(Icon("court", (960, 470), t0, t1, size=380, label=arg), "pop")
        sc.add(Figure([(t0, 1420, FY)], t0 + 0.3, t1, kind="judge", s=0.9, flip=-1), "pop")
    elif k == "bars":
        vals = [(p[2 * j], float(p[2 * j + 1])) for j in range(len(p) // 2)]; mx = max(v for _, v in vals)
        gap = 150 if len(vals) <= 3 else 120
        for j, (lab, v) in enumerate(vals):
            y = 420 + j * gap
            sc.add(Text(lab, (300, y - 40), t0 + 0.2 * j, t1, size=40, fnt=OSW, color=GOLD))
            sc.add(Bar(300, y + 20, 1300, 60, [(t0 + 0.2 * j, 0.0), (t0 + 0.2 * j + 0.8, v / mx)], t0 + 0.2 * j, t1, color=(RED if j == len(vals) - 1 else (90, 110, 160))))
        sc.add(Text("schema semplificato · proporzioni indicative", (960, 860), t0, t1, size=24, fnt=COURR, color=GREY, anchor="mm"))
    elif k == "flow":
        q = arg.split(">")
        if len(q) == 2:
            sc.add(Pill(q[0], (520, 560), t0, t1, size=44))
            sc.add(Arrow((880, 560), (1040, 560), t0 + 0.3, t1, color=RED))
            sc.add(Pill(q[1], (1400, 560), t0 + 0.7, t1, size=44, accent=True))
        else:
            for j, x in enumerate((420, 960, 1500)):
                sc.add(Pill(q[j], (x, 560), t0 + 0.6 * j, t1, size=44, accent=(j == 2)))
            for j, x in enumerate((600, 1140)):
                sc.add(Arrow((x, 560), (x + 180, 560), t0 + 0.3 + 0.6 * j, t1, color=RED))
    elif k == "cover":
        sc.add(Img(cover_folder61(620), (960, 560), t0, t1, anim="drop", rot=-3), "paper")
        sc.add(Stamp("CASO 061", (1180, 360), t0 + 0.6, t1, size=70, rot=-12))
    elif k == "book":
        im = Image.new("RGBA", (420, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im); P = lambda x, y: (x * 420, y * 420)
        g56._book(d, P, 4, (60, 50, 70, 255), p[0].replace(" ", "\n", 1) if len(p[0]) > 10 else p[0], "", 420)
        sc.add(Img(im, (960, 560), t0, t1, anim="drop", rot=-3), "paper")
        sc.add(Pill(p[1] + " · COPERTINA NON ORIGINALE, SCHEMA", (960, 830), t0 + 0.3, t1, size=30))
    elif k == "path":
        rotta(sc, int(arg), t0, t1, i)
    elif k == "set":
        set_el(sc, int(arg), t0, t1)
    elif k == "subscribe":
        sc.add(Img(wordmark(120), (960, 470), t0, t1, anim="pop", shadow=False), "hit")
        sc.add(Pill("OGNI GIORNO UN NUOVO CASO", (960, 640), t0 + 0.4, t1, size=50, accent=True))
    elif k == "fig":
        lab_ = (p[1] if len(p) > 1 and p[1] else None); fx_ = min(1720, 1900 - 13 * len(lab_ or "") - 30)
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
    span_x = max(0.5, (max(los) - min(los)) * k + 0.35); span_y = max(0.3, max(las) - min(las) + 0.25)
    sc_ = min((W_ - 200) / span_x, (H_ - 160) / span_y)
    def P(q):
        lo, la = WPL[q]; return (W_ / 2 + (lo - cx) * k * sc_, H_ / 2 - (la - cy) * sc_)
    for gx in range(0, W_, 70): d.line([(gx, 0), (gx, H_)], fill=(38, 43, 50, 255))
    for gy in range(0, H_, 70): d.line([(0, gy), (W_, gy)], fill=(38, 43, 50, 255))
    km = 10 if span_x * 111 < 80 else (50 if span_x * 111 < 600 else (500 if span_x * 111 < 3000 else 1000)); px = km / 111 * sc_
    d.line([(40, H_ - 40), (40 + px, H_ - 40)], fill=(200, 190, 170, 255), width=4)
    d.text((40, H_ - 48), f"{km} km circa", font=font(COURR, 22), fill=(200, 190, 170, 255), anchor="ls")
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
 1: ("LA FRANCIA DOPO IL 1871 · SCHEMA", [("tricolor_fr", 560, 260, "LA FRANCIA"), ("palazzo", 1000, 260, "IL MINISTERO DELLA GUERRA"), ("magnifier", 1420, 260, "IL CONTROSPIONAGGIO")], "police"),
 3: ("PARIGI · AMBASCIATA TEDESCA · SETTEMBRE 1894 · SCHEMA", [("palazzo", 560, 280, "L'AMBASCIATA"), ("basket", 1000, 260, "IL CESTINO"), ("bordereau", 1420, 260, "IL FOGLIO")], "worker"),
 4: ("MINISTERO DELLA GUERRA · OTTOBRE 1894 · SCHEMA", [("inkpen", 560, 260, "LA DETTATURA"), ("handcuffs", 1000, 260, "L'ARRESTO"), ("cell", 1420, 260, "L'ISOLAMENTO")], "police"),
 5: ("CONSIGLIO DI GUERRA · DICEMBRE 1894 · SCHEMA", [("court", 560, 280, "A PORTE CHIUSE"), ("dossier_secret", 1000, 260, "IL FASCICOLO SEGRETO"), ("gavel", 1420, 260, "IL VERDETTO")], "judge"),
 6: ("ÉCOLE MILITAIRE · 5 GENNAIO 1895 · SCHEMA", [("epaulette", 560, 260, "I GRADI"), ("sword_broken", 1000, 260, "LA SCIABOLA"), ("crowd", 0, 0, "")], "none"),
 7: ("ISOLA DEL DIAVOLO · GUYANA FRANCESE · SCHEMA", [("island", 560, 300, "LO SCOGLIO"), ("hut", 1000, 280, "LA CAPANNA"), ("letter", 1420, 240, "LE LETTERE")], "guard"),
 8: ("PARIGI · CONTROSPIONAGGIO · 1896 · SCHEMA", [("basket", 560, 240, "IL CESTINO"), ("petitbleu", 1000, 260, "IL PETIT BLEU"), ("inkpen", 1420, 260, "LA SCRITTURA")], "police"),
 9: ("PARIGI · 13 GENNAIO 1898 · SCHEMA", [("jaccuse", 560, 300, "L'AURORE"), ("quill", 1000, 260, "ZOLA"), ("crowd", 0, 0, "")], "none"),
 10: ("MINISTERO DELLA GUERRA · AGOSTO 1898 · SCHEMA", [("dossier_secret", 560, 260, "IL FASCICOLO"), ("letter", 1000, 260, "LA LETTERA FALSA"), ("bastille", 1420, 280, "MONT-VALÉRIEN")], "police"),
 11: ("RENNES · AGOSTO-SETTEMBRE 1899 · SCHEMA", [("ship", 560, 260, "IL RITORNO"), ("court", 1000, 280, "IL NUOVO PROCESSO"), ("telegram", 1420, 240, "IL TELEGRAMMA")], "judge"),
 12: ("PARIGI · LUGLIO 1906 · SCHEMA", [("court", 560, 260, "LA CASSAZIONE"), ("legion", 1000, 280, "LA LEGION D'ONORE"), ("kepi", 1420, 240, "IL GRADO")], "police"),
 13: ("IL FASCICOLO APERTO · SCHEMA", [("question", 560, 260, "CHI SAPEVA?"), ("dossier_secret", 1000, 260, "PROVE SEGRETE"), ("magnifier", 1420, 260, "IL METODO")], "expert"),
 14: ("IL VERDETTO · SCHEMA", [("bordereau", 560, 260, "IL FOGLIO"), ("legion", 1000, 260, "INNOCENTE"), ("question", 1420, 250, "LA TUA OPINIONE")], "man"),
}
ROTTA = [("basket", "IL CESTINO", "SET 1894"), ("court", "LA CONDANNA", "DIC 1894"), ("island", "L'ISOLA", "1895-1899"), ("jaccuse", "J'ACCUSE", "GEN 1898"), ("gavel", "RENNES", "SET 1899"), ("legion", "INNOCENTE", "LUG 1906")]
def rotta(sc, n, t0, t1, i):
    """SCENOGRAFIA PRINCIPALE: il percorso del foglio e del capitano, che si accende tappa dopo tappa"""
    sc.add(Pill("IL VIAGGIO DEL FOGLIO E DEL CAPITANO · SCHEMA", (960, 210), t0, t1, size=34))
    xs = [230, 522, 814, 1106, 1398, 1690]
    for j, (ic, nm, yy) in enumerate(ROTTA):
        on = j < n
        tt = t0 + (0.22 * j if on else 0)
        sc.add(Icon(ic if on else "question", (xs[j], 430), tt, t1, size=(200 if on else 130), label=(nm if on else None)), "pop")
        sc.add(Text(yy if on else "?", (xs[j], 580), tt + 0.1, t1, size=30, fnt=OSW, color=(GOLD if on else GREY), anchor="mm"))
        if j < 5: sc.add(Arrow((xs[j] + 105, 430), (xs[j + 1] - 105, 430), tt + 0.2, t1, color=(RED if j < n - 1 else (90, 90, 96))))
    x = xs[max(0, n - 1)]
    sc.add(Figure(walk([(x - 160, FY), (x, FY)], t0 + 0.3, 200), t0, t1, kind="police", s=0.7), "pop")
    sc.add(Pill("ALFRED DREYFUS · SAGOMA", (960, 835), t0 + 0.4, t1, size=30))
    sc.add(Text("schema · luoghi e persone come sagome stilizzate, non in scala · ricostruzione", (960, 892), t0, t1, size=24, fnt=COURR, color=GREY, anchor="mm"))

def set_el(sc, n, t0, t1):
    """SCENOGRAFIE RICORRENTI (13)"""
    title, items, fig = SETS[n]
    sc.add(Pill(title, (960, 300), t0, t1, size=40))
    k = 0
    for (ic, x, sz, lab) in items:
        if ic == "crowd":
            sc.add(Crowd((1200, 420, 1640, 780), 10, t0 + 0.6, t1, s=0.4, seed=n)); continue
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
            sc.add(Stamp(arg, (1440, 345), t, t1, size=(96 if len(arg) <= 16 else int(96 * 16 / len(arg))), rot=-9))
        elif k == "fig":
            stage(sc, cmd, t, t1, a, dur, i)
    for w in words:
        if w[0].lower().startswith("iscrivit"):
            sc.add(SubBell((1480, 835), a + w[1] - 0.1, 4.0), "pop"); break
    sc.footer = F[h] + " · documenti e schemi ricostruiti"
    return sc

def thumbnail(path="thumbnail.jpg"):
    configure(1920, 1080, 30)
    bg = make_bg(61).convert("RGBA"); lay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    im = rich_img("Il foglio\nnel *cestino*", SERIF, 165, color=WHITE, lh=1.0)
    place(lay, im, (90, 130), "la")
    place(lay, fx.icon("bordereau", 520), (1380, 420), "mm")
    f9 = font(SERIF, 300); d.text((1380, 800), "4 ANNI", font=font(OSW, 190, 700), fill=(230, 190, 40, 255), anchor="mm")
    st2 = stamp_img("CASO 061", size=60, rot=-8); place(lay, st2, (1760, 110), "mm")
    f = font(OSW, 88, 700); s_ = "1894-1906"; tw = tl(d, s_, f)
    d.rectangle([90, 700, 90 + tw + 60, 800], fill=(230, 190, 40, 255))
    d.text((120, 750), s_, font=f, fill=(20, 18, 16, 255), anchor="lm")
    place(lay, wordmark(70), (90, 1005), "lm")
    out = Image.alpha_composite(bg, lay).convert("RGB"); out.save(path, quality=92)
    out.resize((320, 180), Image.LANCZOS).save("thumb_small.jpg", quality=90)
