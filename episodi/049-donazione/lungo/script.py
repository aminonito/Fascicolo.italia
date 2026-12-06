STYLE = "fascicolo"
CASE = "FASCICOLO N. 049 · LA DONAZIONE DI COSTANTINO"
TITLE = "L'uomo che smascherò con la grammatica un falso usato per oltre 600 anni"
CH = ["INTRO", "1 · L'IMPERATORE E IL PAPA", "2 · IL DOCUMENTO", "3 · CHI L'HA SCRITTO", "4 · SEI SECOLI DI POTERE", "5 · I PRIMI DUBBI", "6 · LORENZO VALLA", "7 · NAPOLI, 1440", "8 · LE PROVE", "9 · IL PREZZO", "10 · LA STAMPA E LA RIFORMA", "11 · LE DOMANDE APERTE", "12 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Valla': 'Vàlla', 'Wikipedia': 'Uikipèdia', 'EBSCO': 'èbsco', 'Coleman': 'Còlman', 'World': 'Uòrld', 'History': 'Hìstori', 'Information': 'Informèiscion', 'Constitutum': 'Constitùtum', 'Constantini': 'Constantìni', 'Confessio': 'Confèssio', 'Donatio': 'Donàtio', 'Fried': 'Frìd', 'Johannes': 'Iohànnes', 'Corbie': 'Corbì', 'Pipino': 'Pipìno', 'Cerulario': 'Cerulàrio', 'Balsamon': 'Bàlsamon', 'Umberto': 'Umbèrto', 'Candida': 'Càndida', 'Gallicano': 'Gallicàno', 'Ottone': 'Ottóne', 'Cusano': 'Cusàno', 'Piacenza': 'Piacènza', 'Aurispa': 'Aurìspa', 'Loschi': 'Lòschi', 'Quintiliano': 'Quintiliàno', 'Repastinatio': 'Repastinàtio', 'Bartolo': 'Bàrtolo', 'Sassoferrato': 'Sassoferràto', 'Eugenio': 'Eugènio', 'Poggio': 'Pòggio', 'Bracciolini': 'Bracciolìni', 'Elegantiae': 'Elegànzie', 'Erasmo': 'Eràsmo', 'Lovanio': 'Lovànio', 'Ulrich': 'Ùlrich', 'Hutten': 'Hùtten', 'Lutero': 'Lutèro', 'Cromwell': 'Cròmuel', 'Thomas': 'Tòmas', 'Godfray': 'Gòdfrei', 'Steuco': 'Stèuco', 'Baronio': 'Barònio', 'Christian': 'Crìstian', 'Wolff': 'Vòlf', 'Reginald': 'Règinald', 'Pecock': 'Pìcoc', 'Allegheny': 'Àllegheni', 'College': 'Còlleg', 'Yale': 'Ièil', 'University': 'Iunivèrsiti', 'Press': 'Près', 'Basilea': 'Basilèa', 'Bellarmino': 'Bellarmìno', 'Christopher': 'Crìstofer', 'Silvestro': 'Silvèstro', 'Saint-Denis': 'Sen Denì', 'declamatio': 'declamàzio', 'voluptate': 'voluptàte', 'concordantia': 'concordànzia', 'catholica': 'catòlica', 'Epicuro': 'Epicùro', 'Antiochia': 'Antiochìa', 'Calende': 'Calènde', 'Alighieri': 'Alighièri'}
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
