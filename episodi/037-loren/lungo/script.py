STYLE = "fascicolo"
CASE = "FASCICOLO N. 037 · LA DIVA IN CELLA"
TITLE = "La diva in cella"
CH = ["INTRO", "1 · LA RAGAZZA DI POZZUOLI", "2 · IL CINEMA E IL PRODUTTORE", "3 · IL MATRIMONIO IMPOSSIBILE", "4 · I PROTAGONISTI", "5 · IL FISCO DI ALLORA", "6 · LA PRIMA CARTELLA",
      "7 · LA SCELTA", "8 · IL 19 MAGGIO", "9 · DICIASSETTE GIORNI", "10 · I REDDITI DEL 1974", "11 · LA CASSAZIONE", "12 · LE DOMANDE APERTE", "13 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {"Sophia": "Sòfia", "Loren": "Lòren", "Scicolone": "Scicolóne", "Villani": "Villàni", "Romilda": "Romìlda", "Pozzuoli": "Pozzuòli", "Caserta": "Casèrta", "Fiumicino": "Fiumicìno", "Sèvres": "Sèvr", "Ginevra": "Ginévra", "Desideri": "Desidèri", "Euronews": "Euroniùs", "Swissinfo": "Suìssinfo", "Grunge": "Grang", "UPI": "u pi ài", "AP": "a pi", "CNN": "ci enne enne", "IRPEF": "Ìrpef", "Accounting": "Acàunting", "Today": "Tudèi", "Hollywood": "Òllivud", "Cary": "Chèri", "Grant": "Grant", "Frank": "Frènk", "Sinatra": "Sinàtra", "Kafka": "Càfca", "Franz": "Frànz", "MyMovies": "Mài mùvis", "Blitz": "Blìtz", "Affaritaliani": "Affaritaliàni", "Vanoni": "Vanóni", "Aida": "Aìda", "Ciociara": "Ciociàra", "Stuzzicadenti": "Stuzzicadènti", "Little": "Lìtol", "Italy": "Ìtali", "Leonardo": "Leonàrdo", "Sussidiario": "Sussidiàrio", "Edoardo": "Edoàrdo", "Živago": "Givàgo", "Fellini": "Fellìni", "Messico": "Mèssico", "Riccardo": "Riccàrdo"}
    def pr(q):
        for k_, v_ in PRON.items():
            segs = re.split(r"(\[[^\]]*\])", q)
            q = "".join(g if g.startswith("[") else re.sub(r"\b" + k_ + r"\b([.,:;?!]?)", lambda m: "[" + k_ + m.group(1) + "|" + v_ + m.group(1) + "]", g) for g in segs)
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
