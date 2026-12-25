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
from g87 import *
import g87, g86, g85, g84, g83, g82, g81, g80, g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68, fx
from script import SCENES_H, CH

W, H = 1920, 1080
FY = 870
MAPB = (160, 250, 1760, 880)
RBOX = (260, 240, 1660, 860)
MT = "mappa: Natural Earth · schema non in scala"

WK = "Wikipedia"; ITM = "Irish Times (2000-2002)"; DAWN = "Reuters/Dawn (2002)"; NZH = "NZ Herald/The Independent"; CI = "Crime+Investigation"; KO = "KentOnline"; ITV = "ITV (2014)"; HRT = "Heart (2014)"
IDX = "IDEX (2004)"; ICE = "ICE"; LDN = "Londonist"; NAO = "National Audit Office"; LEI = "Leibish"; GIA = "GIA"; SOT = "Sotheby's"; NFX = "Netflix"; AM = "Attractions Management"; AP = "AP/SecurityInfoWatch"; PP = "Police Professional"
_f = {0: [ITM, NZH, CI, WK, DAWN], 1: [WK, ICE, LDN, NAO], 2: [WK, LEI, GIA, NZH, ITM, KO], 3: [NZH, KO, WK, ITM, CI, DAWN], 4: [WK, PP, NZH, CI, KO, ITM], 5: [WK, CI, KO, NZH, ITM],
      6: [WK, CI, KO, NZH, ITM], 7: [NZH, WK, CI, KO, ITM, DAWN], 8: [ITM, KO, WK, CI, DAWN, NZH], 9: [WK, CI, ITM, DAWN, NZH, IDX], 10: [ITM, DAWN, NZH, WK, CI, IDX, KO],
      11: [WK, LDN, AM, AP, SOT, ITV, HRT, KO, NFX], 12: [WK, ITM, KO, CI, NZH, DAWN, IDX], 13: [WK, CI, KO, ITV], 14: []}
F = {k: "Fonti: " + " · ".join(v) for k, v in _f.items()}
F[14] = "Fonti: tutte in descrizione · ricostruzione a scopo divulgativo"

CHT = {1: "L'anno del\n*Millennio*", 2: "La stella del\n*Millennio*", 3: "La banda\ndel *Kent*", 4: "La squadra\n*volante*", 5: "Le prove\n*generali*", 6: "La *trappola*", 7: "Il *7 novembre*", 8: "Le prime\n*ore*", 9: "Il *processo*", 10: "Le sentenze\ne l'*appello*", 11: "Dopo\nil *Dome*", 12: "Le domande\n*aperte*", 13: "La *lezione*", 14: "Il *verdetto*"}
LASTCH = 14

FIRST = {}
for k, (h, _) in enumerate(SCENES_H):
    FIRST.setdefault(h, k)

BOARD = [("RAYMOND BETSON", "40 anni · Chatham", "x"), ("WILLIAM COCKRAM", "49 anni · Catford", "x"), ("ALDO CIARROCCHI", "32 anni · Bermondsey", "x"), ("ROBERT ADAMS", "57 o 58 anni", "x"),
         ("KEVIN MEREDITH", "skipper · Brighton", "x"), ("TERRY MILLMAN", "il motoscafo", "x"), ("LEE WENHAM", "fattorie del Kent", "x")]
BXY = [(330, 400), (760, 400), (1190, 400), (1600, 400), (330, 725), (760, 720), (1190, 725), (1600, 720)]

def board_el(n, t0, t1):
    nodes = {}
    for j in range(n + 1):
        nm, role, kind = BOARD[j]
        nodes[f"n{j}"] = dict(xy=BXY[j], name=nm, role=role, t=t0 + (0.2 if j == n else -5), rot=(-3 + 2 * (j % 3)))
    pairs = [(1, 0), (2, 1), (3, 2), (4, 3), (5, 4), (6, 5)]
    links = [(f"n{p}", f"n{q}", t0 - 5 if max(p, q) < n else t0 + 0.6) for p, q in pairs if max(p, q) <= n]
    return Board(nodes, links, t0, t1, cw=230)

from data import SC
V = {i: b for i, (_, _, b) in enumerate(SC)}

def walk(pts, t0, speed=260):
    keys = [(t0, pts[0][0], pts[0][1])]; t = t0
    for p, q in zip(pts, pts[1:]):
        t += math.dist(p, q) / speed; keys.append((t, q[0], q[1]))
    return keys

ALIAS = {"boat75": "cutter85", "book78": "bookc85", "book81": "bookc85", "books84": "openbook", "car79": "car78", "cash80": "cash82", "clapper75": "film85", "commission81": "commission85",
         "diploma": "cert85", "fakepass": "dossier85", "flag74": "destroyer85", "hand80": "hand", "magazine": "weekly85", "magazine37": "weekly85", "medal": "medal0", "prison69": "cell", "hourglass78": "hourglass82", "phone84": "phone2",
         "screen82": "albo85", "ship81": "ship", "theater84": "theater", "treaty1947": "law", "tv80": "tv85", "uniform80": "uniform", "versions73": "versions83", "war84": "destroyer85",
         "globe84": "globe82", "lastletter83": "signal85", "drops": "pharm84", "door": "door78", "hammer": "gavel", "wallet": "wallet78", "police": "cops78", "register": "notebook46", "man": "person51", "suit": "person51b", "handshake": "shake", "money": "coin", "car": "jeep"}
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
        TL = ["2000: il Millennium Dome a Greenwich", "La Millennium Star: 203 carati", "Due colpi falliti ai furgoni", "Mesi di sorveglianza: sopralluoghi filmati",
              "Il motoscafo e le maree", "Diamanti veri sostituiti da copie", "7 novembre: la ruspa e gli arresti", "Nel Kent altri fermi",
              "2002: condanne fino a 18 anni", "2004: pene ridotte in appello"]
        ICS = ["dome87", "star87", "van", "binoculars", "speed87", "star87_fake", "jcb87", "barn80", "oldbailey76", "sleep87"]
        if n <= 15:
            j0 = max(0, n - 5)
            sc.add(Check([(t0 - 5 if j < n - 1 else t0 + 0.2, f"{j + 1}. {TL[j]}") for j in range(j0, n)], (200, 240), t0, t1, size=36, width=1140))
            sc.add(Icon(ICS[n - 1], (1640, 560), t0 + 0.5, t1, size=260, label=None), "pop")
        else:
            k_ = n - 20
            items = ["Il Dome espone la Millennium Star", "Una banda del Kent punta ai diamanti", "La polizia la segue per mesi", "7 novembre: solo copie, tutti arrestati", "Condanne fino a 18 anni, poi ridotte", "Valori, mente e tempi: versioni diverse"]
            sc.add(Check([(t0 - 5 if j < k_ - 1 else t0 + 0.2, f"{j + 1}. {items[j]}") for j in range(k_)], (220, 270), t0, t1, size=37, width=1060))
            ics = ["dome87", "gang79", "binoculars", "star87_fake", "oldbailey76", "versions83"]
            sc.add(Icon(ics[k_ - 1], (1620, 560), t0 + 0.5, t1, size=260, label=None), "pop")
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
        sc.add(Icon("star87_fake", (960, 560), t0, t1, size=520, label=None), "paper")
        sc.add(Stamp("CASO 087", (1240, 360), t0 + 0.6, t1, size=70, rot=-12))
    elif k == "pl":
        sc.add(Img(plan87_img(int(arg)), (960, 570), t0, t1, anim="drop", rot=0), "paper")
    elif k == "map2":
        q = arg.split(">")
        sc.add(Img(lmap_img(q, q), (960, 560), t0, t1, anim="drop", rot=0), "paper")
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
 1: ("GREENWICH · L'ANNO 2000 · SCHEMA", [("dome87", 560, 260, ""), ("crowd", 0, 0, ""), ("calc", 1420, 220, "")], "none"),
 2: ("LA MONEY ZONE · I DIAMANTI · SCHEMA", [("star87", 560, 260, ""), ("star87_blue", 1000, 240, ""), ("vault87", 1420, 240, "")], "none"),
 3: ("IL KENT E IL SUD DI LONDRA · 2000 · SCHEMA", [("van", 560, 240, ""), ("spike", 1000, 240, ""), ("speed87", 1420, 240, "")], "none"),
 4: ("OPERAZIONE MAGICIAN · SCHEMA", [("binoculars", 560, 240, ""), ("hiddencam", 1000, 240, ""), ("cctv", 1420, 240, "")], "police"),
 5: ("SETTEMBRE-NOVEMBRE 2000 · SCHEMA", [("speed87", 560, 250, ""), ("tide87", 1000, 250, ""), ("jcb87", 1420, 250, "")], "none"),
 6: ("LA TRAPPOLA · SCHEMA", [("star87", 560, 240, ""), ("star87_fake", 1000, 240, ""), ("police84", 1420, 240, "")], "police"),
 7: ("MARTEDÌ 7 NOVEMBRE 2000 · SCHEMA", [("jcb87", 560, 260, ""), ("dome87", 1000, 260, ""), ("speed87", 1420, 240, "")], "none"),
 8: ("LE PRIME ORE · SCHEMA", [("handcuffs", 560, 240, ""), ("barn80", 1000, 240, ""), ("newspaper", 1420, 240, "")], "police"),
 9: ("OLD BAILEY · 2001-2002 · SCHEMA", [("oldbailey76", 560, 260, ""), ("jury", 1000, 260, ""), ("gavel", 1420, 240, "")], "judge"),
 10: ("LE SENTENZE · 2002-2004 · SCHEMA", [("gavel", 560, 240, ""), ("prison", 1000, 240, ""), ("sleep87", 1420, 240, "")], "none"),
 11: ("DOPO IL DOME · 2000-2025 · SCHEMA", [("dome87_night", 560, 250, ""), ("museum", 1000, 240, ""), ("excavator", 1420, 240, "")], "none"),
 12: ("LE DOMANDE APERTE · SCHEMA", [("question81", 560, 240, ""), ("star87_fake", 1000, 240, ""), ("versions83", 1420, 240, "")], "expert"),
 13: ("LA LEZIONE · SCHEMA", [("binoculars", 560, 240, ""), ("shield_ok", 1000, 240, ""), ("museum", 1420, 240, "")], "none"),
}

def plan87_img(n):
    """pianta schematica: deposito di Plumstead -> Dome -> Money Zone -> fiume. n = passo evidenziato"""
    W_, H_ = 1400, 640
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    d.rectangle([0, 0, 260, H_], fill=(46, 70, 110, 255))
    d.text((130, 40), "TAMIGI", font=font(OSW, 34, 700), fill=(200, 220, 240, 255), anchor="mm")
    for y in range(90, H_, 60): d.arc([40, y, 220, y + 30], 200, 340, fill=(120, 160, 200, 255), width=3)
    d.ellipse([360, 120, 920, 560], fill=(220, 220, 214, 255), outline=(20, 18, 16, 255), width=4)
    for k in range(12):
        a = 2 * math.pi * k / 12; x = 640 + 230 * math.cos(a); y = 340 + 180 * math.sin(a)
        d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(236, 190, 40, 255))
    d.rectangle([430, 270, 590, 410], fill=(60, 60, 70, 255), outline=(20, 18, 16, 255), width=3)
    d.text((510, 340), "MONEY\nZONE", font=font(OSW, 28, 700), fill=WHITE + (255,), anchor="mm", align="center")
    d.text((700, 470), "IL DOME", font=font(OSW, 36, 700), fill=(40, 40, 40, 255), anchor="mm")
    d.rectangle([1150, 250, 1340, 430], fill=(70, 60, 50, 255), outline=(20, 18, 16, 255), width=3)
    d.text((1245, 340), "DEPOSITO\nPLUMSTEAD", font=font(OSW, 26, 700), fill=WHITE + (255,), anchor="mm", align="center")
    d.line([(960, 340), (1150, 340)], fill=(200, 190, 170, 255), width=3)
    d.text((1060, 300), "recinzione", font=font(COURR, 20), fill=(200, 190, 170, 255), anchor="mm")
    d.line([(960, 200), (960, 480)], fill=(200, 190, 170, 255), width=4)
    steps = {1: [(1150, 340), (930, 340)], 2: [(930, 340), (760, 340)], 3: [(760, 340), (590, 340)], 4: [(590, 340), (520, 340)], 5: [], 6: [(200, 560), (140, 400)]}
    col = RED + (255,)
    for j in range(1, min(n, 6) + 1):
        pts = steps[j]
        if len(pts) > 1:
            d.line(pts, fill=col if j == n else (200, 120, 110, 255), width=10 if j == n else 6)
            x, y = pts[-1]; d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=col)
    if n >= 5:
        for (x, y) in [(470, 230), (560, 450), (400, 330), (640, 260)]:
            d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(40, 60, 120, 255), outline=WHITE + (255,), width=3)
        d.text((560, 200), "AGENTI", font=font(OSW, 28, 700), fill=(120, 170, 240, 255), anchor="mm")
    if n == 0 or n >= 6:
        d.polygon([(150, 560), (230, 560), (215, 585), (160, 585)], fill=WHITE + (255,))
        d.text((190, 610), "MOTOSCAFO", font=font(OSW, 24, 700), fill=WHITE + (255,), anchor="mm")
    labs = {0: "LA PIANTA", 1: "1 · LA RUSPA PARTE", 2: "2 · DENTRO IL DOME", 3: "3 · LA MONEY ZONE", 4: "4 · LA TECA", 5: "5 · LA TRAPPOLA", 6: "6 · IL FIUME"}
    d.text((W_ - 20, 20), labs.get(n, ""), font=font(OSW, 40, 700), fill=GOLD + (255,), anchor="ra")
    d.text((20, H_ - 14), "schema semplificato · non in scala · posizioni indicative", font=font(COURR, 20), fill=(170, 160, 140, 255), anchor="ls")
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
            if act and act[-1][1].split(":")[0] in ("pl", "plan", "sec", "card", "board", "check", "news", "doc", "map", "lmap", "bars", "tl"): continue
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
    bg = make_bg(87).convert("RGBA"); lay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    im = rich_img("Il diamante\nera *finto*", SERIF, 190, color=WHITE, lh=1.0)
    place(lay, im, (90, 200), "la")
    d.rectangle([1060, 150, 1820, 810], fill=(20, 18, 16, 255))
    d.text((1440, 255), "200 MLN £", font=font(OSW, 150, 700), fill=(226, 182, 60, 255), anchor="mm")
    place(lay, spic87("jcb87", 380), (1250, 610), "mm")
    place(lay, spic87("star87_fake", 330), (1645, 590), "mm")
    st2 = stamp_img("CASO 087", size=60, rot=-8); place(lay, st2, (1760, 100), "mm")
    f = font(OSW, 72, 700); s_ = "LA RUSPA NEL DOME · 2000"; tw = tl(d, s_, f)
    d.rectangle([90, 880, 90 + tw + 60, 975], fill=(230, 190, 40, 255))
    d.text((120, 927), s_, font=f, fill=(20, 18, 16, 255), anchor="lm")
    place(lay, wordmark(70), (90, 1035), "lm")
    out = Image.alpha_composite(bg, lay).convert("RGB"); out.save(path, quality=92)
    out.resize((320, 180), Image.LANCZOS).save("thumb_small.jpg", quality=90)
