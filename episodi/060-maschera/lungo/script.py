STYLE = "fascicolo"
CASE = "FASCICOLO N. 060 · LA MASCHERA DI FERRO"
TITLE = "L'uomo in maschera chiuso in cella per 34 anni senza nome"
CH = ["INTRO", "1 · LA FRANCIA DEL RE SOLE", "2 · I PROTAGONISTI", "3 · L'ARRESTO", "4 · PINEROLO", "5 · IL CONTE DI CASALE", "6 · EXILLES", "7 · L'ISOLA", "8 · LA BASTIGLIA", "9 · LA MORTE E IL NOME", "10 · LA LEGGENDA", "11 · LE IPOTESI", "12 · LE DOMANDE APERTE", "13 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Luigi XIV': 'Luigi quattordicesimo', 'Luigi XIII': 'Luigi tredicesimo', 'Luigi XVI': 'Luigi sedicesimo', 'Luigi XV': 'Luigi quindicesimo', 'Eustache': 'Ustàsc', 'Dauger': 'Dogè', 'Danger': 'Dangè', "d'Angers": 'dangèr', 'Louvois': 'Luvuà', 'Bénigne Dauvergne de Saint-Mars': 'Benìgn Dovèrgn de Sen Mar', 'Saint-Mars': 'Sen Mar', 'Calais': 'Calè', 'Dunkerque': 'Dunkèrk', 'Vauroy': 'Voruà', 'Voltaire': 'Voltèr', 'Marchioly': 'Markiòli', 'Cannes': 'Kann', 'Exilles': 'Exìlles', 'Fouquet': 'Fuchè', 'Nicolas': 'Nicolà', 'Lauzun': 'Losèn', 'Étienne du Junca': 'Etièn du Giuncà', 'du Junca': 'du Giuncà', 'Dumas': 'Dumà', 'Bragelonne': 'Bragelònn', 'Barbezieux': 'Barbesiè', 'Beaufort': 'Bofòr', 'Vermandois': 'Vermanduà', "D'Artagnan": 'Dartagnàn', 'Molière': 'Molièr', 'Bertaudière': 'Bertodièr', 'Saint-Lazare': 'Sen Lazàr', 'Saint-Paul': 'Sen Pòl', 'Cavoye': 'Cavuà', 'Jules Lair': 'Jùl Lèr', 'Georges Mongrédien': 'Giòrg Mongredièn', 'Mongrédien': 'Mongredièn', 'Lérins': 'Lerèn', 'Briançon': 'Briansòn', 'Palteau': 'Paltò', 'Hollywood': 'Hòlliud', 'Vivien de Bulonde': 'Viviàn de Bulònd', 'Bulonde': 'Bulònd', 'Cromwell': 'Cròmuel', 'Alexandre': 'Alexàndr', 'lettre de cachet': 'lettr de cascè', 'Mattioli': 'Mattiòli', 'Ercole Antonio': 'Èrcole Antonio', 'Candia': 'Càndia', 'ISTAT': 'Ìstat', 'Arsenale': 'Arsenàle'}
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
