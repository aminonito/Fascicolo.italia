STYLE = "fascicolo"
CASE = "FASCICOLO N. 039 · IL QUADRO CATTURATO IN MARE"
TITLE = "Il quadro catturato in mare"
CH = ["INTRO", "1 · BRUGES E I MEDICI", "2 · IL PITTORE E IL BANCHIERE", "3 · IL QUADRO", "4 · LA GUERRA DEL MARE", "5 · LA GALEA", "6 · LA CATTURA", "7 · LE PROTESTE", "8 · DANZICA", "9 · L'IMPERATORE E LO ZAR", "10 · NAPOLEONE", "11 · LA GUERRA E LENINGRADO", "12 · OGGI", "13 · LE DOMANDE APERTE", "14 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Memling': 'Mèmling', 'Beneke': 'Bèneke', 'Tani': 'Tàni', 'Tanagli': 'Tanàgli', 'Bruges': 'Brùgge', 'Zwin': 'Zvin', 'Seligenstadt': 'Sèligenstat', 'Rogier': 'Rogiè', 'van': 'van', 'der': 'der', 'Weyden': 'Vàiden', 'Edler': 'Èdler', 'Roover': 'Ròver', 'Florence': 'Flòrens', 'Getty': 'Ghètti', 'Możejko': 'Mogèiko', 'Beata': 'Beàta', 'Warburg': 'Vàrburg', 'Aby': 'Àbi', 'Eyck': 'Èik', 'Jan': 'Ian', 'Heinrich': 'Hàinrich', 'Gustav': 'Gùstav', 'Hotho': 'Hòto', 'Lubecca': 'Lubècca', 'Peter': 'Pìter', 'von': 'fon', 'Danzig': 'Dàntsig', 'Paul': 'Paul', 'Thomas': 'Tòmas', 'Saint': 'Sèint', 'Dunkerque': 'Dunkèrk', 'Southampton': 'Sautàmpton', 'Stade': 'Stàde', 'Utrecht': 'Ùtrecht', 'Gdańsk': 'Gdàinsk', 'Günter': 'Gùnter', 'Grass': 'Gras', 'Charles': 'Sciàrl', 'Ogier': 'Ogiè', 'Dominique': 'Dominìc', 'Vivant': 'Vivàn', 'Denon': 'Denòn', 'Louvre': 'Luvr', 'Napoléon': 'Napoleòn', 'Musée': 'Musè', 'Johann': 'Iòhan', 'Gottfried': 'Gòtfrid', 'Schadow': 'Sciàdo', 'Adam': 'Àdam', 'Breysig': 'Bràisig', 'Willi': 'Vìlli', 'Drost': 'Drost', 'Rhön': 'Ron', 'Helmershausen': 'Hèlmershausen', 'Stanisław': 'Stanìslav', 'Lorentz': 'Lòrenz', 'Ermitage': 'Ermitàsc', 'Conservation': 'Conservèiscion', 'Institute': 'Ìnstitiut', 'Los': 'Los', 'Angeles': 'Ènjeles', 'Wikipedia': 'Uikipèdia', 'Rochelle': 'Roscèl', 'Colonia': 'Colònia', 'Magonza': 'Magònza', 'Fiesolana': 'Fiesolàna', 'Tamigi': 'Tamìgi', 'Rodolfo': 'Rodòlfo', 'Asburgo': 'Asbùrgo'}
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
