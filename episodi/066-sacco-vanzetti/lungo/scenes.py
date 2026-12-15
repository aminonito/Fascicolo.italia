import sys, os, re, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "engine"))
from fi import *
from fx import *
from g66 import *
import g66, g65, fx
from script import SCENES_H, CH

W, H = 1920, 1080
FY = 870
MAPB = (160, 250, 1760, 880)
RBOX = (260, 240, 1660, 860)
MT = "mappa: Natural Earth · schema non in scala"

MG = "Mass.gov"; MM = "Mass Moments"; EB = "EBSCO"; WP = "Wikipedia"; FO = "Focus"; AV = "Avvenire"; TC = "TheCollector"; HI = "History.com"; SP = "Spartacus Educational"
F = {0: "Fonti: " + " · ".join([MG, MM, FO, HI, WP]),
     1: "Fonti: " + " · ".join([WP, TC, MG, SP, EB]),
     2: "Fonti: " + " · ".join([MG, WP, TC, SP, EB, MM]),
     3: "Fonti: " + " · ".join([MG, MM, EB, WP, TC, HI]),
     4: "Fonti: " + " · ".join([MG, WP, TC, HI]),
     5: "Fonti: " + " · ".join([EB, WP, MG, TC, FO]),
     6: "Fonti: " + " · ".join([MG, MM, EB, WP, TC, SP]),
     7: "Fonti: " + " · ".join([FO, TC, WP, EB, SP, MM]),
     8: "Fonti: " + " · ".join([MG, WP, EB, FO, SP, TC]),
     9: "Fonti: " + " · ".join([FO, TC, SP, MM, EB, WP]),
     10: "Fonti: " + " · ".join([MG, MM, WP, TC, AV, FO]),
     11: "Fonti: " + " · ".join([HI, WP, MM, SP, TC]),
     12: "Fonti: " + " · ".join([MG, WP, FO]),
     13: "Fonti: tutte in descrizione · ricostruzione a scopo divulgativo"}

CHT = {1: "L'*America*\ndel 1920", 2: "I *protagonisti*", 3: "Le due *rapine*", 4: "La trappola\ndel *garage*", 5: "Il primo\n*processo*", 6: "*Dedham*, 1921", 7: "Il verdetto\ne il *mondo*", 8: "La *confessione*", 9: "Il *1927*", 10: "Cinquant'anni\n*dopo*", 11: "Le domande\n*aperte*", 12: "La *lezione*", 13: "Il *verdetto*"}
LASTCH = 13

FIRST = {}
for k, (h, _) in enumerate(SCENES_H):
    FIRST.setdefault(h, k)

BOARD = [("NICOLA SACCO", "calzolaio · nato nel 1891", "x"), ("BARTOLOMEO VANZETTI", "pescivendolo · nato nel 1888", "x"), ("WEBSTER THAYER", "il giudice", "x"), ("FREDERICK KATZMANN", "il procuratore", "x"), ("FRED MOORE", "la prima difesa", "x"), ("CELESTINO MADEIROS", "il detenuto · 1925", "x"), ("ALVAN FULLER", "governatore · 1927", "x"), ("MICHAEL DUKAKIS", "governatore · 1977", "x")]
BXY = [(330, 410), (760, 400), (1190, 410), (1600, 400), (330, 720), (760, 725), (1190, 715), (1600, 725)]

def board_el(n, t0, t1):
    nodes = {}
    for j in range(n + 1):
        nm, role, kind = BOARD[j]
        nodes[f"n{j}"] = dict(xy=BXY[j], name=nm, role=role, t=t0 + (0.2 if j == n else -5), rot=(-3 + 2 * (j % 3)))
    pairs = [(1, 0), (2, 0), (3, 2), (4, 0), (5, 4), (6, 2), (7, 6)]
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
        if n in (1, 2, 3):
            items = ["1908: Sacco e Vanzetti emigrano in America", "1917: in Messico per evitare la leva", "24 dic 1919: rapina fallita a Bridgewater", "15 apr 1920: rapina e 2 vittime a Braintree", "5 mag 1920: arrestati sul tram di Brockton", "1920: Vanzetti condannato a Plymouth", "14 lug 1921: condannati a Dedham", "1925: la confessione di Madeiros", "23 ago 1927: l'esecuzione"]
            k_ = {1: 2, 2: 4, 3: 9}[n]
            sc.add(Check([(t0 - 5 if j < k_ - 2 else t0 + 0.2 + 0.4 * (j - k_ + 2), f"{j + 1}. {items[j]}") for j in range(k_)], (240, 250 if k_ < 8 else 215), t0, t1, size=(38 if k_ < 8 else 34), width=960))
            sc.add(Icon({1: "steamship", 2: "payenv", 3: "proclaim"}[n], (1540, 560), t0 + 0.5, t1, size=300, label=None), "pop")
        elif n == 6:
            items = ["Inizio del processo: 21 o 31 maggio 1921?", "Plymouth: 15 anni o da 12 a 15?", "Si conoscono: nel 1916 o nel 1917?", "La confessione: carcere di Dedham o Charlestown?", "Moore lascia: nel 1923 o nel 1924?", "Il berretto: di Sacco o di Vanzetti?"]
            sc.add(Pill("LE CIFRE CHE NON COINCIDONO", (960, 230), t0, t1, size=40, accent=True))
            sc.add(Check([(t0 + 0.45 * j, f"{j + 1}. {items[j]}") for j in range(6)], (240, 310), t0, t1, size=36, width=980))
            sc.add(Icon("question", (1560, 560), t0 + 0.5, t1, size=260, label=None), "pop")
        elif n == 9:
            items = ["Le prove reggono da sole?", "Chi controlla chi giudica?", "I testimoni sono attendibili?", "Una bugia dimostra la colpa?"]
            sc.add(Check([(t0 + 0.9 * j, f"{j + 1}. {items[j]}") for j in range(4)], (240, 320), t0, t1, size=38, width=980))
            sc.add(Icon("magnifier", (1560, 560), t0 + 0.5, t1, size=300, label="PRIMA DI GIUDICARE"), "pop")
        else:
            k_ = n - 10
            items = ["1920: arrestati dopo la rapina di Braintree", "1921: condannati, processo contestato", "1925: la confessione, respinta da Thayer", "1927: giustiziati, proteste nel mondo", "1977: processo non equo, non «innocenti»", "La colpa: storici ancora divisi"]
            sc.add(Check([(t0 - 5 if j < k_ - 1 else t0 + 0.2, f"{j + 1}. {items[j]}") for j in range(k_)], (240, 270), t0, t1, size=38, width=960))
            ics = ["handcuffs", "jury", "note66", "crowd", "proclaim", "scale_tilt"]
            sc.add(Icon(ics[k_ - 1], (1560, 560), t0 + 0.5, t1, size=300, label=None), "pop")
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
        sc.add(Img(cover_folder66(620), (960, 560), t0, t1, anim="drop", rot=-3), "paper")
        sc.add(Stamp("CASO 066", (1180, 360), t0 + 0.6, t1, size=70, rot=-12))
    elif k == "deck":
        deck_el(sc, int(arg), t0, t1)
    elif k == "path":
        rotta(sc, int(arg), t0, t1, i)
    elif k == "set":
        set_el(sc, int(arg), t0, t1)
    elif k == "subscribe":
        sc.add(Img(wordmark(120), (960, 470), t0, t1, anim="pop", shadow=False), "hit")
        sc.add(Pill("OGNI GIORNO UN NUOVO CASO", (960, 640), t0 + 0.4, t1, size=50, accent=True))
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
 1: ("ITALIA E AMERICA · 1908-1920 · SCHEMA", [("steamship", 560, 280, "L'EMIGRAZIONE"), ("factory", 1000, 260, "LE FABBRICHE"), ("radical", 1420, 240, "IL SOSPETTO")], "worker"),
 3: ("BRIDGEWATER E BRAINTREE · SCHEMA", [("van", 560, 260, "LA PAGA"), ("payenv", 1000, 240, "LE BUSTE"), ("car", 1420, 260, "LA FUGA")], "police"),
 4: ("BRIDGEWATER · 5 MAGGIO 1920 · SCHEMA", [("garage", 560, 280, "IL GARAGE"), ("car", 1000, 240, "L'AUTO DI BUDA"), ("tram", 1420, 260, "IL TRAM")], "police"),
 5: ("PLYMOUTH · 1920 · SCHEMA", [("fish", 560, 260, "IL PESCIVENDOLO"), ("eels", 1000, 260, "LE ANGUILLE"), ("court", 1420, 260, "IL TRIBUNALE")], "judge"),
 7: ("IL VERDETTO · 1921 · SCHEMA", [("jury", 560, 260, "LA GIURIA"), ("telegram", 1000, 240, "LA NOTIZIA"), ("crowd", 1420, 240, "LE PROTESTE")], "none"),
 8: ("LA CONFESSIONE · 1925 · SCHEMA", [("note66", 560, 240, "IL BIGLIETTO"), ("magnifier", 1000, 240, "L'INDAGINE"), ("gavel", 1420, 240, "LA DECISIONE")], "judge"),
 9: ("BOSTON · 1927 · SCHEMA", [("statehouse", 560, 280, "IL GOVERNATORE"), ("boxes", 1000, 240, "GLI ATTI"), ("prison", 1420, 260, "CHARLESTOWN")], "suit"),
 10: ("DOPO IL 1927 · SCHEMA", [("oldbook", 560, 240, "I LIBRI"), ("relief", 1000, 260, "IL BASSORILIEVO"), ("proclaim", 1420, 260, "IL PROCLAMA")], "suit"),
 11: ("LE DOMANDE APERTE · SCHEMA", [("bullet3", 560, 260, "LA PERIZIA"), ("question", 1000, 240, "LA COLPA?"), ("scale_tilt", 1420, 240, "IL PROCESSO")], "expert"),
 12: ("LA LEZIONE · SCHEMA", [("magnifier", 560, 240, "LE PROVE"), ("witness", 1000, 240, "I TESTIMONI"), ("scale54", 1420, 240, "IL GIUDIZIO")], "expert"),
 13: ("IL VERDETTO · SCHEMA", [("fish", 560, 240, "IL PESCIVENDOLO"), ("workshoe", 1000, 240, "IL CALZOLAIO"), ("question", 1420, 240, "LA TUA OPINIONE")], "man"),
}

DECK = [("witness", "TESTIMONI INCERTI"), ("cap", "BERRETTO PICCOLO?"), ("bullet3", "PROIETTILE CONTESO"), ("mask", "BUGIE = COLPA?"), ("fish", "ALIBI RESPINTI"), ("eye", "PREGIUDIZIO?")]
_deck = {}
def deck_img(n):
    """SCENOGRAFIA PRINCIPALE: l'aula di Dedham (schema), con le prove che si aggiungono"""
    if n in _deck: return _deck[n]
    W_, H_ = 1500, 620
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_, H_], fill=(58, 44, 34, 255)); d.rectangle([0, 470, W_, H_], fill=(92, 66, 44, 255))
    for k in range(8): d.line([(k * 200, 470), (k * 200 - 80, H_)], fill=(80, 58, 40, 255), width=3)
    d.rectangle([560, 150, 940, 300], fill=(120, 84, 50, 255), outline=(20, 18, 16, 255), width=3)
    d.rectangle([600, 40, 900, 150], fill=(90, 60, 40, 255), outline=(20, 18, 16, 255), width=3)
    d.text((750, 95), "IL GIUDICE", font=font(OSW, 34, 700), fill=(236, 226, 200, 255), anchor="mm")
    d.rectangle([40, 300, 400, 470], fill=(110, 76, 46, 255), outline=(20, 18, 16, 255), width=3)
    d.text((220, 385), "LA GIURIA", font=font(OSW, 34, 700), fill=(236, 226, 200, 255), anchor="mm")
    d.rectangle([1100, 300, 1460, 470], fill=(70, 70, 78, 255), outline=(20, 18, 16, 255), width=3)
    for k in range(9): d.line([(1110 + k * 40, 300), (1110 + k * 40, 470)], fill=(40, 40, 46, 255), width=5)
    d.text((1280, 385), "GLI IMPUTATI", font=font(OSW, 34, 700), fill=(236, 226, 200, 255), anchor="mm")
    spots = [(220, 200), (560, 400), (940, 400), (1280, 200), (420, 560), (820, 560)]
    for j in range(min(n, 6)):
        x, y = spots[j]; ic, lab = DECK[j]
        place(im, fx.icon(ic, 110), (x, y - 40), "mm")
        f = font(OSW, 26, 700); tw = d.textlength(lab, font=f)
        lx = min(max(6, x - tw / 2), W_ - tw - 6); ly = y + 20
        d.rectangle([lx - 6, ly - 2, lx + tw + 6, ly + 34], fill=(14, 12, 11, 235)); d.text((lx, ly), lab, font=f, fill=((255, 220, 90, 255) if j == n - 1 else (255, 255, 255, 255)))
    d.text((W_ - 10, H_ - 10), "aula schematica · non in scala · ricostruzione", font=font(COURR, 22), fill=(220, 210, 190, 255), anchor="rs")
    _deck[n] = im
    return im

def deck_el(sc, n, t0, t1):
    """SCENOGRAFIA PRINCIPALE che torna e si arricchisce: deck:0 aula vuota, deck:1..6 una prova in più, deck:7 tutte"""
    sc.add(Pill("DEDHAM 1921 · LE PROVE DELL'ACCUSA · SCHEMA", (960, 205), t0, t1, size=34))
    sc.add(Img(deck_img(min(n, 6)), (960, 570), t0, t1, anim="drop", rot=0), "paper")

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
    bg = make_bg(66).convert("RGBA"); lay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    im = rich_img("Processo\n*ingiusto*", SERIF, 190, color=WHITE, lh=1.0)
    place(lay, im, (90, 150), "la")
    f2 = font(OSW, 360, 700); d.text((1450, 360), "50", font=f2, fill=(230, 190, 40, 255), anchor="mm")
    f3 = font(OSW, 120, 700); d.text((1450, 610), "ANNI DOPO", font=f3, fill=WHITE + (255,), anchor="mm")
    place(lay, fx.icon("proclaim", 280), (1450, 860), "mm")
    st2 = stamp_img("CASO 066", size=60, rot=-8); place(lay, st2, (1760, 100), "mm")
    f = font(OSW, 80, 700); s_ = "1927 · 1977"; tw = tl(d, s_, f)
    d.rectangle([90, 700, 90 + tw + 60, 810], fill=(230, 190, 40, 255))
    d.text((120, 755), s_, font=f, fill=(20, 18, 16, 255), anchor="lm")
    place(lay, wordmark(70), (90, 1005), "lm")
    out = Image.alpha_composite(bg, lay).convert("RGB"); out.save(path, quality=92)
    out.resize((320, 180), Image.LANCZOS).save("thumb_small.jpg", quality=90)
