STYLE = "fascicolo"
CASE = "FASCICOLO N. 036 · LA DEA IN TRE PEZZI"
TITLE = "La dea in tre pezzi"
CH = ["INTRO", "1 · LA CITTÀ PERDUTA", "2 · LA DEA", "3 · I PROTAGONISTI", "4 · LO SCAVO", "5 · IL VIAGGIO A NORD", "6 · MALIBU, 1988",
      "7 · L'INDAGINE DI ENNA", "8 · LA PROVA NELLA PIETRA", "9 · IL MUSEO SOTTO ACCUSA", "10 · L'ACCORDO E IL RITORNO", "11 · AIDONE, DOPO IL RITORNO", "12 · LE DOMANDE APERTE", "13 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {"Getty": "Ghètti", "Malibu": "Màlibu", "Aidone": "Aidòne", "Sjöqvist": "Sciòkvist", "Stillwell": "Stìluel", "Erik": "Èrik", "Erim": "Èrim", "Kenan": "Kenàn", "Princeton": "Prìnston", "Malcolm": "Màlcom", "Bell": "Bèl", "HISPANORUM": "Ispanòrum", "Smithsonian": "Smitsònian", "Metropolitan": "Metropòlitan", "Interpol": "Ìnterpol", "Trafficking": "Tràfficching", "Culture": "Càlciur", "Project": "Pròject", "Museum": "Miusìam", "Looted": "Lùuted", "Antiquities": "Antìcuitis", "Expo": "Èxpo", "Jean": "Gian", "Paul": "Pol", "Ierone": "Ieróne", "Ducezio": "Ducèzio", "Chiasso": "Chiàsso", "Bisconti": "Biscònti", "Alaimo": "Alàimo", "Bonacasa": "Bonacàsa", "Ferri": "Fèrri", "Iblei": "Ìblei", "Eufronio": "Eufrònio", "Fiumicino": "Fiumicìno", "Panorama": "Panoràma", "Strabone": "Stràbone", "Persefone": "Persèfone", "Demetra": "Demètra", "Cittadella": "Cittadèlla", "Gela": "Gèla", "Enna": "Ènna", "Virginia": "Virgìnia", "Fidia": "Fìdia", "Partenone": "Partenòne", "Armerina": "Armerìna", "Casale": "Casàle", "Gustavo": "Gustàvo", "Orlando": "Orlàndo"}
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
