import sys, os, re, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "engine"))
from fi import *
from fx import *
from g69 import *
import g69, g68, g67, g66, g65, fx
from script import SCENES_H, CH

W, H = 1920, 1080
FY = 870
MAPB = (160, 250, 1760, 880)
RBOX = (260, 240, 1660, 860)
MT = "mappa: Natural Earth · schema non in scala"

WP = "Wikipedia"; SP = "Spink Insider"; AP = "Amusing Planet"; PR = "Portugal Resident"; PM = "PMG"; EB = "Essential Business"
F = {0: "Fonti: " + " · ".join([WP, SP, AP, PR, EB]),
     1: "Fonti: " + " · ".join([WP, SP, PR, PM]),
     2: "Fonti: " + " · ".join([WP, SP, AP, PR]),
     3: "Fonti: " + " · ".join([WP, SP, PR, EB]),
     4: "Fonti: " + " · ".join([WP, SP, AP, PR, EB]),
     5: "Fonti: " + " · ".join([WP, SP, AP, PR, EB]),
     6: "Fonti: " + " · ".join([WP, SP, AP, PR, EB]),
     7: "Fonti: " + " · ".join([WP, SP, AP, PR, EB]),
     8: "Fonti: " + " · ".join([WP, SP, AP, PR, EB]),
     9: "Fonti: " + " · ".join([WP, SP, AP, PR]),
     10: "Fonti: " + " · ".join([WP, SP, PR, EB, PM]),
     11: "Fonti: " + " · ".join([WP, SP, AP, PR, EB]),
     12: "Fonti: " + " · ".join([WP, SP, AP]),
     13: "Fonti: tutte in descrizione · ricostruzione a scopo divulgativo"}

CHT = {1: "Il Portogallo\n*del 1925*", 2: "I *protagonisti*", 3: "La scalata\ndi *Reis*", 4: "Il *piano*", 5: "*Londra*", 6: "In *circolazione*", 7: "La *scoperta*", 8: "Il *processo*", 9: "La causa\ndi *Londra*", 10: "Cosa succede\n*dopo*", 11: "Le domande\n*aperte*", 12: "La *lezione*", 13: "Il *verdetto*"}
LASTCH = 13

FIRST = {}
for k, (h, _) in enumerate(SCENES_H):
    FIRST.setdefault(h, k)

BOARD = [("ALVES REIS", "l'ideatore", "x"), ("JOSÉ BANDEIRA", "il socio", "x"), ("ANTÓNIO BANDEIRA", "diplomatico all'Aia", "x"), ("ADOLF HENNIES", "commerciante tedesco", "x"), ("KAREL MARANG", "uomo d'affari olandese", "x"), ("W. WATERLOW", "la tipografia", "x"), ("BANCO DE PORTUGAL", "la banca centrale", "x"), ("IMPIEGATO DI PORTO", "il primo sospetto", "x")]
BXY = [(330, 410), (760, 400), (1190, 410), (1600, 400), (330, 720), (760, 725), (1190, 715), (1600, 725)]

def board_el(n, t0, t1):
    nodes = {}
    for j in range(n + 1):
        nm, role, kind = BOARD[j]
        nodes[f"n{j}"] = dict(xy=BXY[j], name=nm, role=role, t=t0 + (0.2 if j == n else -5), rot=(-3 + 2 * (j % 3)))
    pairs = [(1, 0), (2, 1), (3, 0), (4, 0), (5, 4), (6, 5), (7, 6)]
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
        pins = p[0].split(","); route = p[1].split(">") if len(p) > 1 and p[1] else []
        ship = p[2] if len(p) > 2 and p[2] else None
        sc.add(Img(atl_img(pins, route, 1400, 620, ship_at=ship), (960, 560), t0, t1, anim="drop", rot=0), "paper")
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
        TL = ["1910-1925: repubblica fragile, escudo debole", "Lug 1924: Reis in cella per 54 giorni", "Il contratto falso con timbri veri", "Dic 1924-gen 1925: l'ordine a Londra", "Feb 1925: le banconote arrivano a Lisbona", "4-6 dic 1925: i doppioni di Porto", "Mag 1930: il processo e le condanne", "1932: la Camera dei Lord dà ragione alla banca", "1926-1955: la repubblica cade, Reis muore povero"]
        if n <= 9:
            k_ = n
            sc.add(Check([(t0 - 5 if j < k_ - 1 else t0 + 0.2, f"{j + 1}. {TL[j]}") for j in range(k_)], (200, 240 if k_ < 8 else 210), t0, t1, size=(38 if k_ < 8 else 33), width=1080))
            sc.add(Icon({1: "bank69", 2: "prison69", 3: "contract", 4: "press", 5: "suitcase", 6: "note500_dup", 7: "gavel", 8: "lords", 9: "palace"}[n], (1600, 560), t0 + 0.5, t1, size=280, label=None), "pop")
        elif n == 10:
            items = ["Le banconote: solo 200.000 o anche un secondo ordine?", "La pena: 20 anni o 8 più 12 di esilio?", "La detenzione del 1924: Porto o Lisbona?", "Hennies: fuggito o condannato in Germania?", "L'accordo: dicembre 1924 o gennaio 1925?", "Le azioni: quante ne servivano per il controllo?"]
            sc.add(Pill("LE CIFRE CHE NON COINCIDONO", (960, 230), t0, t1, size=40, accent=True))
            sc.add(Check([(t0 + 0.45 * j, f"{j + 1}. {items[j]}") for j in range(6)], (220, 310), t0, t1, size=35, width=1060))
            sc.add(Icon("question", (1600, 560), t0 + 0.5, t1, size=240, label=None), "pop")
        elif 11 <= n <= 14:
            k_ = n - 10
            items = ["I documenti: un timbro vero non basta", "I controlli: confrontare i numeri", "Gli avvertimenti: vanno ascoltati", "La fiducia: vale più dei soldi"]
            sc.add(Check([(t0 - 5 if j < k_ - 1 else t0 + 0.2, f"{j + 1}. {items[j]}") for j in range(k_)], (240, 320), t0, t1, size=38, width=1000))
            sc.add(Icon(["waxseal", "magnote", "envelope", "note500"][k_ - 1], (1580, 560), t0 + 0.5, t1, size=280, label="LA LEZIONE"), "pop")
        else:
            k_ = n - 20
            items = ["1924: in cella nasce il piano", "200.000 biglietti vere da 500 escudos", "Una banca, un palazzo, azioni della banca centrale", "Dic 1925: i numeri doppi tradiscono la truffa", "1930 condanna; 1932 la banca vince a Londra", "1926: la repubblica cade; il peso della truffa è discusso"]
            items[1] = "200.000 biglietti veri da 500 escudos"
            sc.add(Check([(t0 - 5 if j < k_ - 1 else t0 + 0.2, f"{j + 1}. {items[j]}") for j in range(k_)], (220, 270), t0, t1, size=37, width=1040))
            ics = ["prison69", "note_stack", "palace", "note500_dup", "lords", "question"]
            sc.add(Icon(ics[k_ - 1], (1600, 560), t0 + 0.5, t1, size=280, label=None), "pop")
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
            sc.add(Text(f"{v:g}", (1660, y + 20), t0 + 0.2 * j + 0.8, t1, size=56, fnt=OSW, color=WHITE, anchor="lm"))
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
    elif k == "lmap":
        pins = p[0].split(","); route = p[1].split(">") if len(p) > 1 and p[1] else []
        sc.add(Img(lmap_img(pins, route), (960, 560), t0, t1, anim="drop", rot=0), "paper")
    elif k == "cover":
        sc.add(Img(cover_folder69(620), (960, 560), t0, t1, anim="drop", rot=-3), "paper")
        sc.add(Stamp("CASO 069", (1180, 360), t0 + 0.6, t1, size=70, rot=-12))
    elif k == "deck":
        deck_el(sc, int(arg), t0, t1)
    elif k == "path":
        rotta(sc, int(arg), t0, t1, i)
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
 1: ("PORTOGALLO · ANNI VENTI · SCHEMA", [("bank69", 560, 280, "LA BANCA CENTRALE"), ("note500", 1000, 300, "L'ESCUDO"), ("caravel", 1420, 260, "L'IMPERO")], "man"),
 3: ("ANGOLA E LISBONA · 1916-1924 · SCHEMA", [("diploma", 560, 260, "IL DIPLOMA"), ("train", 1000, 260, "LE FERROVIE"), ("prison69", 1420, 260, "LA CELLA")], "suit"),
 4: ("LA CELLA · 1924 · SCHEMA", [("prison69", 560, 260, "LA CELLA"), ("magnifier", 1000, 240, "LO STUDIO"), ("contract", 1420, 260, "IL CONTRATTO")], "suit"),
 5: ("HAARLEM E LONDRA · 1924 · SCHEMA", [("press", 560, 260, "LA TIPOGRAFIA"), ("contract", 1000, 260, "I DOCUMENTI"), ("envelope", 1420, 240, "LA LETTERA")], "suit"),
 6: ("LISBONA E PORTO · 1925 · SCHEMA", [("suitcase", 560, 260, "LE VALIGIE"), ("bank69_new", 1000, 280, "LA NUOVA BANCA"), ("palace", 1420, 260, "IL PALAZZO")], "suit"),
 7: ("PORTO · DICEMBRE 1925 · SCHEMA", [("coin", 560, 240, "LO SPORTELLO"), ("magnote", 1000, 280, "I NUMERI"), ("newspaper", 1420, 240, "I GIORNALI")], "expert"),
 8: ("LISBONA · 1925-1930 · SCHEMA", [("note500", 560, 260, "IL RITIRO"), ("court", 1000, 260, "IL TRIBUNALE"), ("crowd", 1420, 240, "IL PUBBLICO")], "judge"),
 9: ("LONDRA · 1926-1932 · SCHEMA", [("bank69", 560, 260, "LA BANCA"), ("scale_tilt", 1000, 260, "LA CAUSA"), ("press", 1420, 260, "LA TIPOGRAFIA")], "judge"),
 10: ("PORTOGALLO · 1926-1955 · SCHEMA", [("crown", 560, 240, "IL REGIME"), ("prison69", 1000, 260, "IL CARCERE"), ("palace", 1420, 260, "IL PALAZZO")], "man"),
 11: ("LE DOMANDE APERTE · SCHEMA", [("note_stack", 560, 260, "QUANTE?"), ("question", 1000, 240, "CHI SAPEVA?"), ("scale_tilt", 1420, 240, "QUANTO PESÒ?")], "expert"),
 12: ("LA LEZIONE · SCHEMA", [("waxseal", 560, 240, "I DOCUMENTI"), ("magnote", 1000, 280, "I CONTROLLI"), ("note500", 1420, 280, "LA FIDUCIA")], "man"),
 13: ("IL VERDETTO · SCHEMA", [("note_stack", 560, 260, "LE BANCONOTE"), ("note500_dup", 1000, 280, "I DOPPIONI"), ("question", 1420, 240, "LA TUA OPINIONE")], "man"),
}

_deck = {}
def deck_img(n):
    """SCENOGRAFIA PRINCIPALE: il viaggio delle banconote Londra -> Lisbona, che si riempie stato dopo stato"""
    if n in _deck: return _deck[n]
    W_, H_ = 1500, 620
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for y in range(H_):
        c = int(24 + 18 * y / H_); d.line([(0, y), (W_, y)], fill=(c + 4, c + 2, c, 255))
    d.rectangle([0, 0, 520, H_], fill=(34, 40, 52, 255)); d.rectangle([980, 0, W_, H_], fill=(52, 40, 32, 255))
    f = font(OSW, 30, 700); fw = (236, 226, 200, 255)
    d.text((260, 30), "LONDRA", font=f, fill=fw, anchor="ma"); d.text((750, 30), "IL VIAGGIO", font=f, fill=fw, anchor="ma"); d.text((1240, 30), "LISBONA", font=f, fill=fw, anchor="ma")
    place(im, fx.icon("press", 260), (260, 230), "mm")
    d.text((260, 370), "LA TIPOGRAFIA", font=font(OSW, 24, 700), fill=fw, anchor="ma")
    place(im, fx.icon("bank69", 220), (1120, 220), "mm")
    d.text((1120, 340), "BANCA CENTRALE", font=font(OSW, 24, 700), fill=fw, anchor="ma")
    if n >= 1:
        place(im, fx.icon("note_stack", 220), (260, 480), "mm")
    if n >= 2:
        place(im, fx.icon("suitcase", 200), (750, 260), "mm")
        d.line([(400, 300), (650, 300)], fill=(200, 50, 40, 255), width=6); d.polygon([(650, 288), (672, 300), (650, 312)], fill=(200, 50, 40, 255))
    if n >= 3:
        d.line([(850, 300), (1010, 400)], fill=(200, 50, 40, 255), width=6)
        place(im, fx.icon("coin", 160), (1100, 480), "mm")
        d.text((1100, 560), "I CONTI", font=font(OSW, 22, 700), fill=fw, anchor="ma")
    if n >= 4:
        place(im, fx.icon("bank69_new", 200), (1360, 230), "mm")
        d.text((1360, 345), "LA NUOVA BANCA", font=font(OSW, 22, 700), fill=fw, anchor="ma")
    if n >= 5:
        place(im, fx.icon("palace", 180), (1360, 470), "mm")
        d.text((1360, 560), "IL PALAZZO", font=font(OSW, 22, 700), fill=fw, anchor="ma")
    if n >= 6:
        place(im, fx.icon("note500_dup", 240), (750, 470), "mm")
        st = stamp_img("DOPPIONI", size=56, rot=-10); place(im, st, (750, 140), "mm")
    d.text((W_ - 10, H_ - 10), "schema non in scala · luoghi, oggetti e persone stilizzati · ricostruzione", font=font(COURR, 22), fill=(220, 210, 190, 255), anchor="rs")
    _deck[n] = im
    return im

def deck_el(sc, n, t0, t1):
    """SCENOGRAFIA PRINCIPALE che torna e si arricchisce: deck:0 parete vuota, deck:1..7 un falso in più, deck:8 tutti timbrati FALSO, 9 il quadro dei testimoni, 10 in aula"""
    m = n
    tit = {0: "IL VIAGGIO DELLE BANCONOTE · SCHEMA", 1: "LONDRA · LE BANCONOTE STAMPATE", 2: "FEBBRAIO 1925 · LA PARTENZA", 3: "LISBONA · I CONTI", 4: "GIUGNO 1925 · LA NUOVA BANCA", 5: "1925 · IL PALAZZO", 6: "DICEMBRE 1925 · I DOPPIONI"}.get(n, "SCHEMA")
    sc.add(Pill(tit, (960, 205), t0, t1, size=34))
    sc.add(Img(deck_img(m), (960, 570), t0, t1, anim="drop", rot=0), "paper")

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
    bg = make_bg(69).convert("RGBA"); lay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    im = rich_img("Banconote\n*vere*", SERIF, 180, color=WHITE, lh=1.0)
    place(lay, im, (90, 400), "la")
    place(lay, fx.icon("note500", 600), (1440, 700), "mm")
    f = font(SERIF, 250, 700); s_ = "200.000"
    d.text((90, 240), s_, font=f, fill=(230, 190, 40, 255), anchor="lm")
    st2 = stamp_img("CASO 069", size=60, rot=-8); place(lay, st2, (1760, 80), "mm")
    f = font(OSW, 80, 700); s_ = "LISBONA 1925"; tw = tl(d, s_, f)
    d.rectangle([90, 820, 90 + tw + 60, 920], fill=(230, 190, 40, 255))
    d.text((120, 870), s_, font=f, fill=(20, 18, 16, 255), anchor="lm")
    place(lay, wordmark(70), (90, 1005), "lm")
    out = Image.alpha_composite(bg, lay).convert("RGB"); out.save(path, quality=92)
    out.resize((320, 180), Image.LANCZOS).save("thumb_small.jpg", quality=90)
