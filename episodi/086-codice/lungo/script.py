STYLE = "fascicolo"
CASE = "FASCICOLO N. 086 · IL LIBRO NEL GARAGE"
TITLE = "Il libro di 850 anni ritrovato in un garage"
CH = ["INTRO", "1 · LA CITTÀ DEI PELLEGRINI", "2 · IL LIBRO DI SAN GIACOMO", "3 · L'ARCHIVIO", "4 · L'ELETTRICISTA", "5 · IL GIORNO DEL FURTO", "6 · UN ANNO DI INDAGINI", "7 · LA SVOLTA", "8 · IL GARAGE DI MILLADOIRO", "9 · I SOLDI DELLA CATTEDRALE", "10 · IL PROCESSO", "11 · IL TRIBUNALE SUPREMO", "12 · DOPO IL GARAGE", "13 · LE DOMANDE APERTE", "14 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'YouTube': 'Iutùb', 'Compostela': 'Compostèla', 'Milladoiro': 'Miliadòiro', 'Callistino': 'Callistìno', 'José Manuel Fernández Castiñeiras': 'Hosè Manuèl Fernàndes Castignèiras', 'Fernández Castiñeiras': 'Fernàndes Castignèiras', 'José María Díaz': 'Hosè Marìa Dìas', 'José Manuel': 'Hosè Manuèl', 'Manuel': 'Manuèl', 'Julián Barrio': 'Huliàn Bàrrio', 'Diego Gelmírez': 'Diègo Gelmìres', 'Gelmírez': 'Gelmìres', 'Aymeric Picaud': 'Emerìc Picò', 'Liber Sancti Jacobi': 'Lìber Sàncti Iàcobi', 'Congaudeant catholici': 'Congaudèant catòlici', 'Fidel Fita': 'Fidèl Fìta', 'Walter Muir Whitehill': 'Uòlter Miùr Uàitil', 'Arnaldo de Monte': 'Arnàldo de Mònte', 'Negreira': 'Negrèira', 'O Grove': 'O Gròve', 'Sanxenxo': 'Sanscènscio', 'Lanzada': 'Lansàda', 'Coruña': 'Corùgna', 'Audiencia': 'Audiènsia', 'Carmen Ventoso': 'Càrmen Ventòso', 'robo': 'ròbo', 'León': 'Leòn', 'Pamplona': 'Pamplòna', 'Burgos': 'Bùrgos', 'Galizia': 'Galìzia', 'Cluny': 'Clunì', 'Unesco': 'Unèsco', 'Turpino': 'Turpìno', 'Pseudo-Turpino': 'Psèudo Turpìno', 'Reims': 'Rèms', 'Girolamini': 'Girolàmini', 'Pirenei': 'Pirenèi', 'facsimile': 'facsìmile', 'facsimili': 'facsìmili', 'Santiago': 'Santiàgo', 'Barcellona': 'Barcellòna', 'Supremo': 'Suprèmo'}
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
