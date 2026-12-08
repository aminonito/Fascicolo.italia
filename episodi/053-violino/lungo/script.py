STYLE = "fascicolo"
CASE = "FASCICOLO N. 053 · IL VIOLINO RUBATO"
TITLE = "Il violino da 4 milioni rubato e suonato di nascosto per quasi 50 anni"
CH = ["INTRO", "1 · CREMONA", "2 · IL VIOLINO DEL 1713", "3 · IL VIOLINISTA", "4 · 28 FEBBRAIO 1936", "5 · LE PRIME ORE", "6 · L'UOMO DEL LOCALE ACCANTO", "7 · GLI ANNI NASCOSTI", "8 · LA CONFESSIONE", "9 · IL RITORNO", "10 · JOSHUA BELL", "11 · LA METROPOLITANA", "12 · LE DOMANDE APERTE", "13 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Huberman': 'Ùberman', 'Huberman,': 'Ùberman,', 'Stradivari': 'Stradivàri', 'Altman': 'Àltman', 'Carnegie': 'Carnègi', 'Hall': 'Hòl', 'Bell': 'Bèll', 'Joshua': 'Giòsciua', 'Brainin': 'Bràinin', 'Beare': 'Bìar', 'Gibson': 'Ghìbson', 'Tarisio': 'Tarìsio', 'EBSCO': 'èbsco', 'Strad': 'Stràd', 'Guarneri': 'Guarnèri', 'Washington': 'Uòscington', 'Connecticut': 'Connèticat', 'Danbury': 'Dènberi', 'Bethel': 'Bètel', 'Bronisław': 'Bronìsuaf', 'Częstochowa': 'Cestokòva', 'Joachim': 'Iòakim', 'Brahms': 'Bràms', 'Furtwängler': 'Furtvèngler', 'Einstein': 'Àinstain', 'Weingarten': 'Uàingarten', 'Gene': 'Gìn', 'Associated': 'Assòsieited', 'Press': 'Prèss', 'Times': 'Tàims', 'York': 'Iòrk', 'Mozart': 'Mòzart', 'Proms': 'Pròms', 'Royal': 'Ròial', 'Albert': 'Àlbert', 'Taylor': 'Tèilor', 'Tom': 'Tòm', 'Romance': 'Romàns', 'Violin': 'Vàiolin', 'JSTOR': 'gèi stòr', 'Daily': 'Dèili', 'NPR': 'enne pi erre', 'PBS': 'pi bi esse', 'Avery': 'Èiveri', 'Fisher': 'Fìscer', 'Prize': 'Pràiz', 'Union': 'Iùnion', 'Station': 'Stèiscion', 'Mendelssohn': 'Mèndelson', 'Symphony': 'Sìnfoni', 'National': 'Nèscional', 'American': 'Amèrican', 'Scholar': 'Scòlar', 'Russian': 'Ràscian', 'Bear': 'Bèar', 'Penn': 'Pènn', 'State': 'Stèit', 'Franck': 'Frànk', 'César': 'Sezàr', 'Charles': 'Ciàrls', 'Norbert': 'Nòrbert', 'Metropolitan': 'Metropòlitan', 'Museum': 'Miùsium', 'Met': 'Mèt', 'Smithsonian': 'Smitsònian', 'Julian': 'Giùlian', 'Wilhelm': 'Vìlhelm', 'Pulitzer': 'Pùlitzer', 'Post': 'Pòst', 'Bach': 'Bàk', 'Plaza': 'Plàza', 'George': 'Giòrg', 'Alfred': 'Àlfred', 'Wikipedia': 'Uikipèdia', 'Adelina': 'Adelìna', 'Antonius': 'Antònius', 'Stradivarius': 'Stradivàrius', 'Cremonensis': 'Cremonènsis', 'Faciebat': 'Facièbat', 'Anno': 'Ànno', 'Johannes': 'Iohànnes', 'Amadeus': 'Amadèus', 'Boston': 'Bòston', 'Patti,': 'Pàtti,'}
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
