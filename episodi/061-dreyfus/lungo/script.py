STYLE = "fascicolo"
CASE = "FASCICOLO N. 061 · L'AFFARE DREYFUS"
TITLE = "Il foglio nel cestino che condannò un innocente: l'affare Dreyfus"
CH = ["INTRO", "1 · LA FRANCIA DEL 1894", "2 · I PROTAGONISTI", "3 · IL FOGLIO NEL CESTINO", "4 · L'ARRESTO", "5 · IL PROCESSO SEGRETO", "6 · LA DEGRADAZIONE", "7 · L'ISOLA DEL DIAVOLO", "8 · LA SCOPERTA DI PICQUART", "9 · J'ACCUSE", "10 · IL FALSO CROLLA", "11 · RENNES", "12 · LA RIABILITAZIONE", "13 · LE DOMANDE APERTE E LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Alfred': 'Àlfred', 'Dreyfus': 'Drèifus', 'Mulhouse': 'Mulùs', 'Lucie': 'Lusì', 'Mathieu': 'Matiè', 'Max von Schwartzkoppen': 'Max fon Sciuàrzcoppen', 'Schwartzkoppen': 'Sciuàrzcoppen', 'Panizzardi': 'Panizzàrdi', 'Sandherr': 'Sandèr', 'Henry': 'Anrì', 'Picquart': 'Pikàr', 'Ferdinand Walsin Esterhazy': 'Ferdinàn Valsèn Ésterasi', 'Esterhazy': 'Ésterasi', 'Émile Zola': 'Emìl Zolà', 'Zola': 'Zolà', 'Marie Bastian': 'Marì Bastiàn', 'Bastian': 'Bastiàn', 'du Paty de Clam': 'du Patì de Clàm', 'Bertillon': 'Bertiiòn', 'Rennes': 'Renn', 'Loubet': 'Lubè', 'Félix Faure': 'Felìx Fòr', "L'Aurore": 'Loròr', 'Clemenceau': 'Clemansò', 'Cavaignac': 'Cavegnàc', 'Cuignet': 'Cuignè', 'Mont-Valérien': 'Mon Valeriàn', 'Scheurer-Kestner': 'Sciurèr Kestnèr', 'Le Figaro': 'Le Figarò', 'Guyana': 'Guiàna', 'Cayenna': 'Caienna', 'Carpentras': 'Carpantrà', 'Montparnasse': 'Monparnàss', 'École Militaire': 'Ecòl Militèr', 'petit bleu': 'petì blö', 'bordereau': 'bordrò', 'Nizza': 'Nizza', 'Alsazia': 'Alsàzia', 'Prussia': 'Prùssia', 'Saint-Martin-de-Ré': 'Sen Martèn de Rè', 'Shakespeare': 'Scèspir', 'Dubois': 'Dubuà', 'Pantheon': 'Pànteon', 'Lorena': 'Lorèna'}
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
