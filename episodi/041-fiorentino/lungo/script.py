STYLE = "fascicolo"
CASE = "FASCICOLO N. 041 · IL DIAMANTE SPARITO"
TITLE = "Il diamante sparito per 100 anni"
CH = ["INTRO", "1 · LA PIETRA", "2 · LE LEGGENDE", "3 · I MEDICI", "4 · IL PATTO DEL 1737", "5 · VIENNA", "6 · IL 1918", "7 · L'ESILIO", "8 · LA SPARIZIONE", "9 · LA FUGA DI ZITA", "10 · IL SEGRETO", "11 · LA RIVELAZIONE", "12 · DI CHI È?", "13 · LE DOMANDE APERTE", "14 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    text = text.replace("Money.it", "[Money.it|Mòni punto it]").replace("habsburger.net", "[habsburger.net|hàbsburgher punto net]").replace("Habsburger.net", "[Habsburger.net|Hàbsburgher punto net]")
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Köchert': 'Kèchert', 'Christoph': 'Crìstof', 'Karl': 'Carl', 'von': 'fon', 'Habsburg': 'Hàbsburg', 'Babler': 'Bàbler', 'Andreas': 'Andrèas', 'Québec': 'Chebèc', 'Prangins': 'Prangèn', 'Wartegg': 'Vàrteg', 'Eckartsau': 'Èckartsau', 'Persenbeug': 'Pèrsenboig', 'Lorenz': 'Lòrenz', 'Simeon': 'Simeòn', 'New': 'Niù', 'York': 'Iòrc', 'Times': 'Tàims', 'Der': 'Der', 'Spiegel': 'Spìghel', 'Tavernier': 'Tavernié', 'Jean-Baptiste': 'Gian Batìst', 'Leopold': 'Lèopold', 'Berchtold': 'Bèrctold', 'Horthy': 'Hòrti', 'Cardiff': 'Càrdiff', 'Britannica': 'Britànnica', 'Smithsonian': 'Smitsònian', 'Euronews': 'Euroniùs', 'Fanpage': 'Fanpèig', 'Lang': 'Lèng', 'Antiques': 'Antìcs', 'Museum': 'Miusìam', 'Diamonds': 'Dàiamonds', 'Washington': 'Uòscington', 'Post': 'Post', 'Daily': 'Dèili', 'Beast': 'Bìst', 'Wikipedia': 'Uikipèdia', 'Saint-Germain': 'Sèn Germèn', 'Studentoli': 'Studèntoli', 'Golconda': 'Golcònda', 'Fascicolo': 'Fascìcolo', 'Sissi': 'Sìssi', 'Zita': 'Zita', 'Gastone': 'Gastòne'}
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
