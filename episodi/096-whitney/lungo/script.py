STYLE = "fascicolo"
CASE = "FASCICOLO N. 096 · IL CAVALIERE BIANCO DI WALL STREET"
TITLE = "L'uomo che fermò il panico del 1929 con 205 dollari e finì a Sing Sing"
CH = ['INTRO', '1 · L\'EPOCA', '2 · L\'UOMO', '3 · IL GIOVEDÌ NERO', '4 · IL CAVALIERE BIANCO', '5 · LA SEC', '6 · GLI AFFARI', '7 · I TITOLI DEGLI ALTRI', '8 · IL CROLLO', '9 · IL PROCESSO', '10 · SING SING', '11 · DOPO', '12 · LE DOMANDE', '13 · LA LEZIONE', 'IL VERDETTO']
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'YouTube': 'Iutùb', 'Richard Whitney': 'Rìciard Uìtni', 'Whitney': 'Uìtni', 'Richard': 'Rìciard', 'George Sheldon': 'Giòrg Scèldon', 'George Lutes': 'Giòrg Liùts', 'George': 'Giòrg', 'Wall Street': 'Uòll Strìt', 'New York Times': 'Niu Iòrk Tàims', 'New York': 'Niu Iòrk', 'New England': 'Niu Ìngland', 'New Jersey': 'Niu Gèrsi', 'Sing Sing': 'Sing Sìng', 'Harvard Crimson': 'Hàrvard Crìmson', 'Harvard': 'Hàrvard', 'Groton': 'Gròton', 'J.P. Morgan': 'Gèi Pì Mòrgan', 'Morgan': 'Mòrgan', 'U.S. Steel': 'Iu Es Stìl', 'Thomas Lamont': 'Tòmas Làmont', 'Albert Wiggin': 'Àlbert Uìggin', 'Chase': 'Ceis', 'Charles Mitchell': 'Ciàrls Mìcel', 'National City': 'Nèscional Sìti', 'HistoryNet': 'Hìstori Nèt', 'Charles Gay': 'Ciàrls Ghèi', 'Gay': 'Ghèi', 'Thomas Dewey': 'Tòmas Diùi', 'Dewey': 'Diùi', 'William Douglas': 'Uìlliam Dàglas', 'Douglas': 'Dàglas', 'William McChesney Martin': 'Uìlliam Mac Cèsni Màrtin', 'Martin': 'Màrtin', 'Joseph Kennedy': 'Giòseph Kènnedi', 'John Kennedy': 'Gion Kènnedi', 'Kennedy': 'Kènnedi', 'Franklin Roosevelt': 'Frànklin Rùsvelt', 'Roosevelt': 'Rùsvelt', 'Far Hills': 'Far Hils', 'Ossining': 'Òssining', 'Grand Central': 'Grand Sèntral', 'Distilled Liquors': 'Distìlld Lìcors', 'Jersey Lightning': 'Gèrsi Làitning', 'Porcellian': 'Porsèllian', 'Boston': 'Bòston', 'Massachusetts': 'Massaciùsets', 'SEC': 'esse e ci', 'Gertrude Sands': 'Gèrtrud Sènds', 'Ferdinand Pecora': 'Ferdinànd Pècora', 'Time': 'Tàim', 'Fortune': 'Fòrciun', 'MoneyWeek': 'Mani Uìk', 'Malcolm Mackay': 'Màlcom Mackài', 'Mackay': 'Mackài', 'William Manchester': 'Uìlliam Mèncester', 'Wikipedia': 'Uikipèdia', 'Howland Davis': 'Hàuland Dèivis', 'Blair Williams': 'Blèr Uìlliams', 'Dick': 'Dik', 'Gallup': 'Gàllap', 'Federal Reserve': 'Fèderal Risèrv', 'Washington': 'Uòscington', 'Hudson': 'Hàdson', 'Manhattan': 'Menhàttan', 'Florida': 'Flòrida', 'Lutes': 'Liùts', 'Lamont': 'Làmont', 'Wiggin': 'Uìggin', 'Sheldon': 'Scèldon', 'Mitchell': 'Mìcel', 'Crimson': 'Crìmson', 'Davis': 'Dèivis', 'Williams': 'Uìlliams', 'Manchester': 'Mèncester', 'Nicosia': 'Nicosìa'}
    def pr(q):
        for k_, v_ in PRON.items():
            segs = re.split(r"(\[[^\]]*\])", q)
            q = "".join(g if g.startswith("[") else re.sub(r"(?<!['’])\b" + re.escape(k_) + r"(?![\w'])([.,:;?!]?)", lambda m: "[" + k_ + m.group(1) + "|" + v_ + m.group(1) + "]", g) for g in segs)
        return q
    parts = re.split(r"(\[[^\]]*\])", text)
    text = "".join(q if q.startswith("[") else pr(q) for q in parts)
    parts = re.split(r"(\[[^\]]*\])", text)
    text = "".join(q if q.startswith("[") else re.sub(r"\b(\d+)\b", lambda m: f"[{m.group(1)}|{num2words(int(m.group(1)), lang='it')}]", q) for q in parts)
    text = re.sub(r"\[([^|\]]*)\|([^\]]*)\]([.,:;?!])", r"[\1\3|\2\3]", text)
    out, cur, depth = [], "", 0
    for k, c in enumerate(text):
        cur += c
        if c == "[": depth += 1
        elif c == "]": depth -= 1
        nxt = text[k + 1] if k + 1 < len(text) else " "
        if depth == 0 and c in ".?:!" and nxt == " ":
            out.append([cur.strip(), .3]); cur = ""
        elif depth == 0 and c == "]" and cur.rstrip("]").endswith((".", "?", ":")) and nxt == " ":
            out.append([cur.strip(), .3]); cur = ""
    if cur.strip(): out.append([cur.strip(), .3])
    out[-1][1] = .6
    return (ch, [tuple(p) for p in out])

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import SC
SCENES_H = [S(ch, t) for ch, t, _ in SC]
SCENES = [p for _, p in SCENES_H]
HEADERS = [CH[h] for h, _ in SCENES_H]

def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
