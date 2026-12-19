STYLE = "fascicolo"
CASE = "FASCICOLO N. 075 · SPARITI DA ALCATRAZ"
TITLE = "La zattera di 50 impermeabili e i 3 uomini spariti da Alcatraz"
CH = ["INTRO", "1 · L'ISOLA", "2 · I PROTAGONISTI", "3 · IL PIANO", "4 · LA NOTTE", "5 · LA SCOPERTA", "6 · LA CACCIA", "7 · LE CONCLUSIONI", "8 · LA FINE DI ALCATRAZ", "9 · DOPO", "10 · LE DOMANDE APERTE", "11 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Anglin': 'Ànglin', 'Allen West': 'Àllen Uèst', 'West': 'Uèst', 'Clarence': 'Clèrens', 'John William': 'Gion Uìlliam', 'John Paul Scott': 'Gion Pol Scot', 'John': 'Gion', 'Frank Lee Morris': 'Frank Li Mòrris', 'Angel Island': 'Èingel Àiland', 'Golden Gate Bridge': 'Gòlden Ghèit Brìg', 'Golden Gate': 'Gòlden Ghèit', 'Leavenworth': 'Lìvenuorth', 'Cronkhite Beach': 'Cronkàit Bìc', 'Marin': 'Marìn', 'Clint Eastwood': 'Clint Ìstud', 'Robert Checchi': 'Ròbert Chècchi', 'Checchi': 'Chècchi', 'Fort Point': 'Fort Pòint', 'Horseshoe Bay': 'Òrsciu Bèi', 'Deltares': 'Deltàres', 'MythBusters': 'Mit Bàsters', 'Bill Long': 'Bil Long', 'Donalsonville': 'Dònalsonvil', 'Ruskin': 'Ràskin', 'Robert Kennedy': 'Ròbert Kènnedi', 'Washington': 'Uòscinton', 'Don Siegel': 'Don Sìgol', 'Campbell Bruce': 'Càmpbel Brus', 'Escape from Alcatraz': 'Iskèip from Àlcatraz', 'Darl Parker': 'Darl Pàrker', 'Parker': 'Pàrker', 'Scott': 'Scot', 'FBI': 'effe bi ài', 'NPR': 'enne pi erre', 'DNA': 'di enne a', 'US Marshals Service': 'iu es Màrsciall Sèrvis', 'Marshals': 'Màrsciall', 'marshal': 'màrsciall', 'Federal Bureau of Prisons': 'Fèderal Biùro of Prìsons', 'American Heritage': 'Amèrican Hèritage', 'History': 'Hìstori', 'Marina Green': 'Marìna Grin', 'Richmond': 'Rìcmond', 'Bank of Columbia': 'Benk of Colòmbia', 'Juan Manuel de Ayala': 'Juàn Manuèl de Aiàla', 'Isla de los Alcatraces': 'Ìsla de los Alcatràces', 'Al Capone': 'Al Capòne', 'Alfred': 'Àlfred', 'Atlanta': 'Atlànta', 'Kansas': 'Kènsas'}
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
