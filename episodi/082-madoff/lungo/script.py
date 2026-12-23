STYLE = "fascicolo"
CASE = "FASCICOLO N. 082 · LO SCHEMA MADOFF"
TITLE = "L'ex bagnino che inventò 65 miliardi di dollari: lo schema Madoff"
CH = ["INTRO", "1 · L'EX BAGNINO", "2 · L'UOMO DEL NASDAQ", "3 · I PROTAGONISTI", "4 · IL RAMO SEGRETO", "5 · LA PROMESSA", "6 · L'ANALISTA DI BOSTON", "7 · LA SEC", "8 · AUTUNNO 2008", "9 · 10 E 11 DICEMBRE", "10 · IL PROCESSO", "11 · I SOLDI E LE VITTIME", "12 · DOMANDE E LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Brooklyn Law School': 'Brùclin Lò Scùl', 'Investment Securities': 'Invèstment Sechiùritis', 'Lehman Brothers': 'Lìman Bràders', 'New City': 'Niu Sìti', 'FBI': 'èffe bi ài', 'SEC': 'Sèc', 'Consob': 'Cònsob', 'Upper East Side': 'Àpper Ist Sàid', 'Bernard Madoff': 'Bèrnard Mèidof', 'Madoff': 'Mèidof', 'Harry Markopolos': 'Hèrri Markòpolos', 'Markopolos': 'Markòpolos', 'Queens': 'Kuìns', 'Hofstra': 'Hòfstra', 'Nasdaq': 'Nàsdac', 'Lipstick Building': 'Lìpstik Bìlding', 'Rampart': 'Ràmpart', 'Boston': 'Bòston', 'Ruth Alpern': 'Rut Àlpern', 'Ruth': 'Rut', 'Peter': 'Pìter', 'Andrew': 'Èndru', 'Mark': 'Mark', 'Friehling': 'Frìling', 'Denny Chin': 'Dèni Cin', 'Butner': 'Bàtner', 'Irving Picard': 'Èrving Picàrd', 'Picard': 'Picàrd', 'Richard Breeden': 'Rìciard Brìden', 'Breeden': 'Brìden', 'Steven Spielberg': 'Stìven Spìlberg', 'Spielberg': 'Spìlberg', 'Kevin Bacon': 'Kèvin Bèicon', 'Elie Wiesel': 'Èli Vizèl', 'JPMorgan': 'Gei Pi Mòrgan', 'Wall Street': 'Uòll Strìt', 'Long Island': 'Long Àiland', 'Laura Taylor Swain': 'Lòra Tèilor Suèin', 'Annette Bongiorno': 'Annètt Bongiorno', 'Daniel Bonventre': 'Dàniel Bonvèntre', 'JoAnn Crupi': 'Gioàn Crùpi', 'Brooklyn': 'Brùclin', 'Manhattan': 'Manhàttan', 'Alabama': 'Alabàma', 'feeder': 'fìder', 'UniCredit': 'Unicrèdit', 'Pioneer': 'Paionìr', 'Santander': 'Santandèr', 'BNP Paribas': 'Bi En Pi Paribà', 'David Kotz': 'Dèivid Kots', 'Kotz': 'Kots', 'David': 'Dèivid', 'Far Rockaway': 'Far Ròcaway', 'Laurelton': 'Lòrelton', 'Ralph': 'Ràlf', 'Sylvia': 'Sìlvia', 'Third Avenue': 'Tèrd Àveniu', 'Carlo Ponzi': 'Carlo Ponzi', 'Banco Popolare': 'Banco Popolare', 'YouTube': 'Iutùb', 'split strike conversion': 'split stràik convèrsion', 'New York': 'Niu Iòrk', 'Kingate': 'Kìnghet', 'Primeo': 'Prìmeo'}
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
