STYLE = "fascicolo"
CASE = "FASCICOLO N. 051 · L'ATTACCO ALLA BANCA D'ITALIA"
TITLE = "L'uomo che controllava le banche arrestato, prosciolto dopo 810 giorni"
CH = ["INTRO", "1 · LA BANCA DEI CONTROLLI", "2 · IL PROFESSORE DI BRONI", "3 · L'UOMO DELLA VIGILANZA", "4 · GLI ANNI DIFFICILI", "5 · LE ISPEZIONI SCOMODE", "6 · LA SIR E LA BANCA SARDA", "7 · SABATO 24 MARZO 1979", "8 · LE REAZIONI", "9 · L'ESTATE DEL 1979", "10 · IL PROSCIOGLIMENTO", "11 · DOPO", "12 · LE DOMANDE APERTE", "13 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Baffi': 'Bàffi', 'Sarcinelli': 'Sarcinèlli', 'Broni': 'Bròni', 'Ciampi': 'Ciàmpi', 'Bocconi': 'Boccòni', 'Masera': 'Masèra', 'Rainer': 'Ràiner', 'Rovelli': 'Rovèlli', 'Sindona': 'Sindòna', 'Ambrosoli': 'Ambròsoli', 'Piccone': 'Piccòne', 'Foglio': 'Fòglio', 'Doppiozero': 'Doppiozèro', 'Basilea': 'Basilèa', 'Andreatta': 'Andreàtta', 'Spaventa': 'Spavènta', 'Panorama': 'Panoràma', 'Riva': 'Rìva', 'Carli': 'Càrli', 'Azzolini': 'Azzolìni', 'Lincei': 'Lincèi', 'Wikipedia': 'Uikipèdia', 'QuiFinanza': 'Quifinànza', 'LegnanoNews': 'Legnanoniùs', 'Barucci': 'Barùcci', 'Times': 'Taims', 'York': 'Iork', 'Financial': 'Fainànsial', 'Calvi': 'Càlvi', 'Baffigi': 'Baffìgi', 'Einaudi': 'Einàudi', 'Cambridge': 'Chèimbrigg', 'Sylos': 'Sìlos', 'Labini': 'Labìni', 'Pandolfi': 'Pandòlfi', 'Jemolo': 'Jèmolo', 'Koch': 'Còc', 'Nazionale': 'Nazionàle', 'Pavia': 'Pavìa', 'Piacenza': 'Piacènza', 'Monti': 'Mónti', 'Moro': 'Mòro', 'Sardo': 'Sàrdo', 'Fani': 'Fàni', 'SIR': 'Sìr', 'CCT': 'ci ci tì', 'Beniamino': 'Beniamìno', 'Occhiuto': 'Occhiùto', 'Dizionario': 'Dizionàrio'}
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
