STYLE = "fascicolo"
CASE = "FASCICOLO N. 067 · IL PITTORE CHE TRUFFÒ GÖRING"
TITLE = "Il pittore che truffò Göring con un falso Vermeer e si salvò confessando: Han van Meegeren"
CH = ["INTRO", "1 · L'OLANDA DI VERMEER", "2 · I PROTAGONISTI", "3 · IL PITTORE RIFIUTATO", "4 · LA CENA DI EMMAUS", "5 · LA FABBRICA DEI VERMEER", "6 · LA MINIERA DI SALE", "7 · L'ARRESTO E LA CONFESSIONE", "8 · IL QUADRO DAVANTI AI TESTIMONI", "9 · IL PROCESSO", "10 · COSA SUCCEDE DOPO", "11 · LE DOMANDE APERTE", "12 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Han van Meegeren': 'Han van Mèeghren', 'Van Meegeren': 'Van Mèeghren', 'van Meegeren': 'van Mèeghren', 'Meegeren': 'Mèeghren', 'Johannes Vermeer': 'Iohànnes Vermèer', 'Vermeer': 'Vermèer', 'Abraham Bredius': 'Àbraham Brèdius', 'Bredius': 'Brèdius', 'Dirk Hannema': 'Dirk Hànnema', 'Hannema': 'Hànnema', 'Boijmans': 'Bòimans', 'Daniël George van Beuningen': 'Dàniel Giòrg van Bèuninghen', 'van Beuningen': 'van Bèuninghen', 'Alois Miedl': 'Àlois Mìdel', 'Miedl': 'Mìdel', 'Hermann Göring': 'Èrman Ghèring', 'Göring': 'Ghèring', 'Harry Anderson': 'Hèrri Ànderson', 'Paul Coremans': 'Pòl Còremans', 'Coremans': 'Còremans', 'Deventer': 'Dèventer', 'Delft': 'Dèlft', 'Rotterdam': 'Ròtterdam', 'Amsterdam': 'Àmsterdam', 'Laren': 'Làren', 'Roquebrune': 'Rocbrùn', 'Keizersgracht': 'Kàizersgraht', 'Emmaus': 'Èmmaus', 'Pieter de Hooch': 'Pìter de Hòh', 'de Hooch': 'de Hòh', 'Mauritshuis': 'Màuritshaus', 'Rijksmuseum': 'Ràiksmuseum', 'Frans Hals': 'Frans Hals', 'Haarlem': 'Hàarlem', 'Anna de Voogt': 'Anna de Vòot', 'Johanna Oerlemans': 'Iohànna Ùrlemans', 'Willem van der Vorm': 'Uìllem van der Vorm', 'van der Vorm': 'van der Vorm', 'Burlington Magazine': 'Bùrlington Magazìn', 'Monuments Men': 'Mòniuments Men', 'Carnegie Mellon': 'Carnègi Mèllon', 'Pittsburgh': 'Pìtsburg', 'Caravaggio': 'Caravàggio', 'Società Rembrandt': 'Società Rèmbrandt', 'Rembrandt': 'Rèmbrandt', 'Primavera': 'Primavèra', 'Nizza': 'Nìzza', 'Costa Azzurra': 'Còsta Azzùrra', 'Terzo Reich': 'Tèrzo Ràich'}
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
