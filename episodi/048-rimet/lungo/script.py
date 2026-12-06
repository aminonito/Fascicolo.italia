STYLE = "fascicolo"
CASE = "FASCICOLO N. 048 · LA COPPA RIMET"
TITLE = "La coppa nascosta in una scatola da scarpe e rubata 2 volte"
CH = ["INTRO", "1 · LA COPPA", "2 · L'ITALIA", "3 · LA GUERRA", "4 · IL RITORNO", "5 · LONDRA, 1966", "6 · IL RISCATTO", "7 · LA TRAPPOLA", "8 · IL CANE", "9 · DOPO LONDRA", "10 · PER SEMPRE AL BRASILE", "11 · RIO, 1983", "12 · L'INDAGINE", "13 · LE DOMANDE APERTE", "14 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Rimet': 'Rimè', 'Jules': 'Jùl', 'Lafleur': 'Laflèr', 'Abel': 'Abèl', 'Cartier': 'Cartié', 'Barassi': 'Baràssi', 'Ottorino': 'Ottorìno', 'Unitas': 'Ùnitas', 'Colombes': 'Colòmb', 'Cevenini': 'Ceveníni', 'Mauro': 'Màuro', 'Wikipedia': 'Uikipèdia', 'Focus': 'Fòcus', 'Linkiesta': 'Linkièsta', 'Maracanã': 'Maracanà', 'UEFA': 'Uèfa', 'FIFA': 'Fìfa', 'FA': 'effe a', 'Hall': 'Hòl', 'Fame': 'Fèim', 'Stampex': 'Stàmpecs', 'Central': 'Sèntral', 'Westminster': 'Uèstminster', 'History': 'Hìstori', 'Answers': 'Ànsers', 'Flying': 'Flàiing', 'Squad': 'Scuòd', 'Scotland': 'Scòtland', 'Yard': 'Iàrd', 'Jackson': 'Gèkson', 'Joe': 'Giò', 'Mears': 'Mìrs', 'Goal': 'Gòl', 'Buggy': 'Bàghi', 'Charles': 'Ciàrls', 'Len': 'Lèn', 'Irish': 'Àirish', 'Times': 'Tàims', 'Battersea': 'Bàttersi', 'Park': 'Pàrk', 'Edward': 'Èduard', 'Betchley': 'Bècli', 'Fox': 'Fòcs', 'News': 'Niùs', 'Beulah': 'Biùla', 'Hill': 'Hìl', 'Norwood': 'Nòruud', 'David': 'Dèivid', 'Corbett': 'Còrbet', 'Pickles': 'Pìkols', 'Gipsy': 'Gìpsi', 'Manchester': 'Mèncester', 'Alfândega': 'Alfàndega', 'Estado': 'Estàdu', 'Minas': 'Mìnas', 'Lance': 'Lànce', 'BBC': 'bi bi ci', 'CBF': 'ci bi effe', 'João': 'Gioàn', 'Batista': 'Batìsta', 'Maia': 'Màia', 'Pelé': 'Pelè', 'AFP': 'a effe pi', 'Mário': 'Màriu', 'Zagallo': 'Zagàllo', 'Antônio': 'Antòniu', 'Setta': 'Sètta', 'AETV': 'a e ti vi', 'Sérgio': 'Sèrgiu', 'Pereira': 'Perèira', 'Ayres': 'Àires', 'Peralta': 'Peràlta', 'Belo': 'Bèlo', 'Horizonte': 'Orizònci', 'Francisco': 'Francìsco', 'José': 'Giosé', 'Rocha': 'Ròscia', 'Rivera': 'Rivèra', 'Luiz': 'Luìs', 'Vieira': 'Viéira', 'Silva': 'Sìlva', 'Juan': 'Juàn', 'Carlos': 'Càrlos', 'Hernández': 'Ernàndes', 'Adriana': 'Adriàna', 'Montevideo': 'Montevidèo', 'Uruguay': 'Uruguài', 'Amsterdam': 'Àmsterdam', 'Vittoria': 'Vittòria', 'Agência': 'Agènsia', 'Brasil': 'Brasìu', 'cruzeiros': 'cruzèiros', 'Jean': 'Gìn', 'Romania': 'Romanìa'}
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
