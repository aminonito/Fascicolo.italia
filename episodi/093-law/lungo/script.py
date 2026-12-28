STYLE = "fascicolo"
CASE = "FASCICOLO N. 093 · LA BOLLA DI JOHN LAW"
TITLE = "Il giocatore condannato a morte che fece salire un'azione da 500 a 10.000: John Law"
CH = ['INTRO', '1 · LA FRANCIA DEL 1715', '2 · IL GIOCATORE', '3 · IL PIANO', '4 · LA BANCA', '5 · IL MISSISSIPPI', '6 · LA FEBBRE', '7 · IL PADRONE DEI CONTI', '8 · LE CREPE', '9 · IL CROLLO', '10 · LA FUGA', '11 · VENEZIA', '12 · LE DOMANDE APERTE', '13 · LA LEZIONE', 'IL VERDETTO']
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'YouTube': 'Iutùb', 'John Law': 'Gion Lò', 'Law': 'Lò', 'John': 'Gion', 'Edward Wilson': 'Èduard Uìlson', 'Wilson': 'Uìlson', 'Elizabeth Villiers': 'Elìsabet Vìliers', 'Lauriston': 'Lòriston', 'Money and Trade Considered': 'Màni end Trèid Consìderd', 'Katherine Knollys': 'Kàterin Nòulis', 'Knollys': 'Nòulis', 'Undiscovered Scotland': 'Andiscàverd Scòtland', 'Wikipedia': 'Uikipèdia', 'Winton': 'Uìnton', 'Linkiesta': 'Linkiesta', 'EBSCO': 'Èbsco', 'Historic New Orleans Collection': 'Istòric Niù Òrlins Collècscion', 'Mississippi Historical Society': 'Missisìppi Istòrical Sosàieti', 'New Orleans': 'Niù Òrlins', 'Nouvelle-Orléans': 'Nuvèl Orleàn', 'Mississippi': 'Missisìppi', 'Louisiana': 'Luisiàna', 'Banque Générale': 'Banc Generàl', 'Banque Royale': 'Banc Roiàl', 'Compagnie des Indes': 'Compagnì de Zànd', 'Quincampoix': 'Canchenpuà', 'Louis-le-Grand': 'Luì le Gran', 'Vendôme': 'Vandòm', 'Melun': 'Melàn', 'Londonderry': 'Londondèrri', 'Lord': 'Lord', 'Montesquieu': 'Monteschiù', 'Schumpeter': 'Sciùmpeter', 'Galbraith': 'Gàlbreit', 'Kindleberger': 'Kìndlberger', 'La Rochelle': 'La Roscèl', 'Amiens': 'Amièn', 'Tours': 'Tur', 'Lione': 'Lione', 'Amsterdam': 'Àmsterdam', 'Edimburgo': 'Edimburgo', 'Ridotto': 'Ridotto', 'Copenaghen': 'Copenàghen', 'Bruxelles': 'Brussèl', 'Versailles': 'Versài', 'Orléans': 'Orleàn', 'Geminiano': 'Geminiàno', 'Moisè': 'Moisè'}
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
