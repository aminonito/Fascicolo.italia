STYLE = "fascicolo"
CASE = "FASCICOLO N. 074 · IL PAESE INVENTATO"
TITLE = "L'uomo che vendette un paese che non esisteva: 200.000 sterline e una giungla"
CH = ["INTRO", "1 · L'EPOCA", "2 · IL PROTAGONISTA", "3 · LA CONCESSIONE", "4 · LA MACCHINA DI LONDRA", "5 · LA PARTENZA", "6 · LA SCOPERTA", "7 · IL SOCCORSO", "8 · IL PROCESSO", "9 · DOPO POYAIS", "10 · LE DOMANDE APERTE", "11 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'MacGregor': 'Mac Grègor', 'Gregor': 'Grègor', 'Poyais': 'Poiàis', 'Saint Joseph': 'Sent Giòsef', 'Black River': 'Blèk Rìver', 'Honduras Packet': 'Ondùras Pàket', 'Honduras': 'Ondùras', 'Kennersley Castle': 'Kènnersli Càsol', 'Kennersley': 'Kènnersli', 'Leith': 'Lìt', 'Glasgow': 'Glàsgou', 'Thomas Strangeways': 'Tòmas Strèinguèis', 'Strangeways': 'Strèinguèis', 'Belize': 'Belìz', 'Marshal Bennett': 'Màrsciall Bènnet', 'Bennett': 'Bènnet', 'Edward Codd': 'Èduard Kod', 'Hector Hall': 'Èctor Hol', 'Skene': 'Skìn', 'Sir John Perring': 'Sèr Gion Pèrring', 'Perring': 'Pèrring', 'William John Richardson': 'Uìlliam Gion Rìciardson', 'Rob Roy': 'Rob Ròi', 'Maria Bowater': 'Maria Bòuoter', 'Josefa Aristeguieta y Lovera': 'Hosèfa Aristeghièta i Lovèra', 'Simón Bolívar': 'Simòn Bolìvar', 'Bolívar': 'Bolìvar', 'Amelia Island': 'Amìlia Àiland', 'Cazique': 'Cassìche', 'Mosquito': 'Moschìto', 'George Frederic Augustus': 'Giòrg Frèderic Augùstus', 'La Force': 'La Fòrs', 'Tothill Fields': 'Tòtil Fìlds', 'Westminster': 'Uèstminster', 'James Hastie': 'Gèims Hèsti', 'Stirlingshire': 'Stìrlingscir', 'Highlands': 'Hàilands', 'Daniel': 'Dèniel', 'Francisco de Miranda': 'Francisco de Miranda', 'Cartagena de Indias': 'Cartahèna de Ìndias', 'Porto Bello': 'Porto Bello', 'Rio de la Hacha': 'Rìo de la Àcia', 'Sketch of the Mosquito Shore': 'Skèc of de Moschìto Sciòr', 'Consob': 'Cònsob', 'Miskito': 'Mìskito', 'Caracas': 'Caràcas', 'City': 'Sìti', 'Edimburgo': 'Edimburgo', 'Gran Bretagna': 'Gran Bretagna'}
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
