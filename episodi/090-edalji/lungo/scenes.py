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
from g90 import *
import g90, g89, g88, g87, g86, g85, g84, g83, g82, g81, g80, g79, g78, g77, g76, g75, g74, g73, g72, g71, g70, g69, g68, fx
from script import SCENES_H, CH

W, H = 1920, 1080
FY = 870
MAPB = (160, 250, 1760, 880)
RBOX = (260, 240, 1660, 860)
MT = "mappa: Natural Earth · schema non in scala"

WK = "Wikipedia"; ACD = "Arthur Conan Doyle Encyclopedia"; SP = "The Spectator (26/1/1907)"; OU = "Open University"; BH = "British Heritage"; MM = "Murder Mayhem"
MF = "Mental Floss"; BI = "The Better India"; VW = "Victorian Web (Weaver)"; HN = "Hansard (10/6/1907)"; GEN = "storia generale"
_f = {0: [WK, ACD, SP, BH], 1: [GEN, ACD, WK], 2: [WK, OU, MM, BI, VW], 3: [WK, SP, MM], 4: [WK, SP, BH, MM], 5: [WK, OU, MM, SP, VW], 6: [WK, ACD, SP, MM, BI, MF],
      7: [WK, ACD, SP, BH, MM], 8: [WK, SP, MM, BH], 9: [ACD, BH, SP, WK], 10: [SP, ACD, BI, MM, VW, WK, OU], 11: [WK, MF, BH, BI, MM, ACD, SP],
      12: [OU, WK, HN, BH, VW, SP], 13: [OU, WK, BI, SP, VW, BH, MM], 14: [WK, MM, MF, ACD], 15: [WK, VW, SP], 16: []}
F = {k: "Fonti: " + " · ".join(v) for k, v in _f.items()}
F[16] = "Fonti: tutte in descrizione · ricostruzione a scopo divulgativo"

CHT = {1: "Great\n*Wyrley*", 2: "Il vicario\ndi *Bombay*", 3: "Le prime\n*lettere*", 4: "La\n*persecuzione*", 5: "I *protagonisti*", 6: "*1903*", 7: "La notte\ndel *pony*", 8: "Le *prove*", 9: "Il *processo*", 10: "Tre anni\nin *cella*", 11: "Arriva\n*Conan Doyle*", 12: "La\n*commissione*", 13: "*Dopo*", 14: "Le domande\n*aperte*", 15: "La *lezione*", 16: "Il *verdetto*"}
LASTCH = 16

FIRST = {}
for k, (h, _) in enumerate(SCENES_H):
    FIRST.setdefault(h, k)

BOARD = [("GEORGE EDALJI", "avvocato, 27 anni nel 1903", "x"), ("SHAPURJI EDALJI", "il padre, vicario", "x"), ("CHARLOTTE EDALJI", "la madre", "x"), ("HORACE E MAUD", "fratello e sorella", "x"),
         ("CAP. GEORGE ANSON", "capo della polizia", "x"), ("ARTHUR CONAN DOYLE", "lo scrittore", "x"), ("HERBERT GLADSTONE", "ministro dell'Interno", "x")]
BXY = [(330, 400), (760, 400), (1190, 400), (1600, 400), (330, 725), (760, 720), (1190, 725), (1600, 720)]

def board_el(n, t0, t1):
    nodes = {}
    for j in range(n + 1):
        nm, role, kind = BOARD[j]
        nodes[f"n{j}"] = dict(xy=BXY[j], name=nm, role=role, t=t0 + (0.2 if j == n else -5), rot=(-3 + 2 * (j % 3)))
    pairs = [(1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 5)]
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
        TL = ["Great Wyrley: il vicario nato a Bombay", "Lettere anonime: 1888 e 1892-1895", "Il capo della polizia sospetta George", "1903: arrestato per il pony, 7 anni",
              "Gli attacchi continuano mentre è in cella", "10.000 firme; esce nel 1906 senza grazia", "1907: Doyle, la commissione, la grazia"]
        ICS = ["vicarage90", "anon90", "police84", "jury89", "field90", "petition90", "pardon90"]
        if n <= 15:
            j0 = max(0, n - 5)
            sc.add(Check([(t0 - 5 if j < n - 1 else t0 + 0.2, f"{j + 1}. {TL[j]}") for j in range(j0, n)], (200, 240), t0, t1, size=36, width=1140))
            sc.add(Icon(ICS[n - 1], (1640, 560), t0 + 0.5, t1, size=260, label=None), "pop")
        else:
            k_ = n - 20
            items = ["1903: 7 anni a un avvocato molto miope", "Prove fragili, attacchi anche dopo l'arresto", "10.000 firme e la campagna di Conan Doyle", "1907: grazia ma nessun risarcimento", "1907: nasce la Corte d'appello penale", "Chi ferì gli animali? Mai stabilito"]
            sc.add(Check([(t0 - 5 if j < k_ - 1 else t0 + 0.2, f"{j + 1}. {items[j]}") for j in range(k_)], (220, 270), t0, t1, size=37, width=1060))
            ics = ["glasses90", "field90", "acd90", "nocomp90", "cca90", "pony90_q"]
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
        sc.add(Icon("reading90", (960, 560), t0, t1, size=520, label=None), "paper")
        sc.add(Stamp("CASO 090", (1240, 360), t0 + 0.6, t1, size=70, rot=-12))
    elif k == "pl":
        sc.add(Img(plan90_img(int(arg)), (960, 570), t0, t1, anim="drop", rot=0), "paper")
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
 1: ("STAFFORDSHIRE · FINE OTTOCENTO · SCHEMA", [("vicarage90", 560, 260, ""), ("mine83", 1000, 240, ""), ("train90", 1420, 240, "")], "man"),
 2: ("BOMBAY → INGHILTERRA · SCHEMA", [("church49", 560, 240, ""), ("openbook", 1000, 230, ""), ("vicarage90", 1420, 250, "")], "priest"),
 3: ("1888 · LA CANONICA · SCHEMA", [("anon90", 560, 250, ""), ("letters75", 1000, 230, ""), ("notebook46", 1420, 230, "")], "none"),
 4: ("1892-1895 · LA PERSECUZIONE · SCHEMA", [("anon90", 560, 240, ""), ("hoax90", 1000, 250, ""), ("key90", 1420, 230, "")], "police"),
 6: ("1903 · I CAMPI DI NOTTE · SCHEMA", [("field90", 560, 260, ""), ("gang90", 1000, 240, ""), ("vicarage90_night", 1420, 250, "")], "police"),
 7: ("17-18 AGOSTO 1903 · SCHEMA", [("bedroom90", 560, 250, ""), ("pony90_q", 1000, 250, ""), ("train90", 1420, 230, "")], "police"),
 8: ("LE PROVE · SCHEMA", [("razor90", 560, 240, ""), ("coat90", 1000, 250, ""), ("boots90", 1420, 240, "")], "expert"),
 9: ("STAFFORD · OTTOBRE 1903 · SCHEMA", [("oldbailey76", 560, 250, ""), ("jury89", 1000, 250, ""), ("gavel", 1420, 230, "")], "judge"),
 10: ("1903-1906 · SCHEMA", [("prison90", 560, 250, ""), ("field90", 1000, 240, ""), ("petition90", 1420, 240, "")], "none"),
 11: ("1906-1907 · L'INDAGINE DELLO SCRITTORE · SCHEMA", [("acd90", 560, 260, ""), ("reading90", 1000, 250, ""), ("telegraph90", 1420, 240, "")], "none"),
 12: ("LONDRA · 1907 · SCHEMA", [("commission90", 560, 250, ""), ("pardon90", 1000, 240, ""), ("nocomp90", 1420, 240, "")], "suit"),
 13: ("1907-1953 · SCHEMA", [("cca90", 560, 250, ""), ("office90", 1000, 240, ""), ("book90", 1420, 240, "")], "none"),
 14: ("LE DOMANDE APERTE · SCHEMA", [("gang90", 560, 240, ""), ("sailor90", 1000, 250, ""), ("edalji90_q", 1420, 250, "")], "expert"),
 15: ("LA LEZIONE · SCHEMA", [("magnifier", 560, 230, ""), ("glasses90", 1000, 250, ""), ("cca90", 1420, 240, "")], "none"),
}

def plan90_img(n):
    """pianta semplificata del villaggio (schema, non in scala): canonica, chiesa, stazione, campo della miniera. n = passo"""
    W_, H_ = 1400, 640
    im = Image.new("RGBA", (W_, H_), (30, 34, 40, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W_ - 1, H_ - 1], outline=(120, 110, 90, 255), width=3)
    fo = font(OSW, 30, 700); fs = font(COURR, 22)
    d.line([(60, 120), (1340, 120)], fill=(130, 130, 130, 255), width=6)
    for x in range(70, 1340, 30): d.line([(x, 112), (x, 128)], fill=(130, 130, 130, 255), width=3)
    d.text((1330, 96), "FERROVIA", font=fs, fill=(170, 170, 170, 255), anchor="rs")
    d.rectangle([980, 90, 1120, 150], fill=(90, 80, 70, 255), outline=(200, 190, 170, 255), width=3); d.text((1050, 120), "STAZIONE", font=fs, fill=WHITE + (255,), anchor="mm")
    d.rectangle([200, 300, 420, 470], fill=(70, 66, 60, 255), outline=(230, 190, 60, 255), width=4); d.text((310, 330), "CANONICA", font=fo, fill=WHITE + (255,), anchor="mm")
    d.rectangle([450, 330, 560, 470], fill=(60, 56, 52, 255), outline=(150, 150, 150, 255), width=3); d.text((505, 352), "CHIESA", font=fs, fill=(200, 200, 200, 255), anchor="mm")
    fld = (on := n >= 3)
    d.rectangle([860, 330, 1260, 560], fill=((52, 74, 48, 255) if on else (40, 50, 40, 255)), outline=((230, 190, 60, 255) if on else (100, 110, 100, 255)), width=4)
    d.text((1060, 360), "CAMPO DELLA MINIERA", font=fo, fill=WHITE + (255,), anchor="mm")
    if n >= 3:
        im.alpha_composite(spic90("pony90", 150), (985, 390))
    if n >= 2:
        for (x, y) in ((700, 250), (760, 520), (1250, 250), (600, 560), (180, 560)):
            d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(200, 60, 50, 255))
        d.text((950, 60), "● episodi «vicini alla canonica» (accuse di Anson) · indicativi", font=fs, fill=(220, 120, 110, 255), anchor="mm")
    if n >= 4:
        d.line([(420, 300), (1000, 150)], fill=GOLD + (255,), width=5); d.text((600, 190), "IL MATTINO: VERSO IL TRENO", font=fs, fill=GOLD + (255,), anchor="mm")
    if n >= 5:
        for q in range(9):
            x = 440 + q * 46; y = 500 + (q % 2) * 14 + q * 3
            d.ellipse([x - 7, y - 4, x + 7, y + 4], fill=(170, 140, 100, 255))
        d.text((650, 560), "IMPRONTE? (versione della polizia)", font=fs, fill=(220, 200, 160, 255), anchor="mm")
    if n >= 6:
        for x in (620, 680, 740, 800): d.line([(x, 380), (x, 430)], fill=(150, 120, 80, 255), width=4)
        d.line([(610, 400), (810, 400)], fill=(150, 120, 80, 255), width=3); d.text((710, 352), "RECINTI E FOSSI", font=fs, fill=(220, 200, 160, 255), anchor="mm")
    if n >= 7:
        d.line([(420, 450), (640, 470), (860, 450)], fill=RED + (255,), width=7); d.text((640, 490), "LA TESI DELL'ACCUSA", font=fs, fill=(240, 120, 110, 255), anchor="mm")
    if n >= 8:
        d.text((310, 280), "DOYLE: CON QUELLA VISTA?", font=fs, fill=GOLD + (255,), anchor="mm")
    labs = {1: "IL VILLAGGIO", 2: "GLI EPISODI DEL 1903", 3: "18 AGOSTO · IL PONY", 4: "IL MATTINO DOPO", 5: "IMPRONTE?", 6: "DI NOTTE, CON LA MIOPIA", 7: "LA TESI DELL'ACCUSA", 8: "IL SOPRALLUOGO DI DOYLE"}
    d.text((W_ - 20, 20 + 160), labs.get(n, ""), font=font(OSW, 36, 700), fill=GOLD + (255,), anchor="ra")
    d.text((20, 20), "PIANTA SEMPLIFICATA · NON IN SCALA", font=font(OSW, 28, 700), fill=GOLD + (255,), anchor="la")
    d.text((W_ - 20, H_ - 14), "schema · posizioni indicative", font=fs, fill=(170, 160, 140, 255), anchor="rs")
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
    bg = make_bg(90).convert("RGBA"); lay = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    im = rich_img("L'avvocato\n*miope*\ncondannato", SERIF, 140, color=WHITE, lh=1.0)
    place(lay, im, (90, 170), "la")
    d.rectangle([1040, 110, 1830, 840], fill=(20, 18, 16, 255))
    f2 = font(OSW, 290, 700); d.text((1435, 360), "7 ANNI", font=f2, fill=(226, 182, 60, 255), anchor="mm")
    d.rounded_rectangle([1150, 560, 1720, 800], 30, fill=(214, 204, 184, 255))
    gl = spic90("glasses90", 520).crop((0, 0, 520, 470)); place(lay, gl, (1435, 650), "mm")
    st2 = stamp_img("CASO 090", size=60, rot=-8); place(lay, st2, (1760, 100), "mm")
    f = font(OSW, 66, 700); s_ = "CONAN DOYLE INDAGA DAVVERO"; tw = tl(d, s_, f)
    d.rectangle([90, 880, 90 + tw + 60, 975], fill=(230, 190, 40, 255))
    d.text((120, 927), s_, font=f, fill=(20, 18, 16, 255), anchor="lm")
    place(lay, wordmark(70), (90, 1035), "lm")
    out = Image.alpha_composite(bg, lay).convert("RGB"); out.save(path, quality=92)
    out.resize((320, 180), Image.LANCZOS).save("thumb_small.jpg", quality=90)
