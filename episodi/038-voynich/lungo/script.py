STYLE = "fascicolo"
CASE = "FASCICOLO N. 038 · IL LIBRO ILLEGGIBILE"
TITLE = "Il libro illeggibile"
CH = ["INTRO", "1 · IL LIBRO", "2 · LA CORTE DI PRAGA", "3 · LE LETTERE A ROMA", "4 · DUE SECOLI DI SILENZIO", "5 · I PROTAGONISTI", "6 · LA VENDITA SEGRETA", "7 · IL LIBRAIO RIVOLUZIONARIO", "8 · LA FALSA SOLUZIONE", "9 · I CRITTOGRAFI", "10 · YALE", "11 · LA PROVA DEL CARBONIO", "12 · LE DOMANDE APERTE", "13 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {"Voynich": "Vòinich", "Wilfrid": "Uìlfrid", "Yale": "Iéil", "Horčický": "Òrcitski", "Tepenec": "Tèpenets", "Jacobus": "Iàcobus", "Baresch": "Bàresc", "Marci": "Màrzi", "Kircher": "Kìrker", "Athanasius": "Atanàsius", "Beckx": "Bècs", "Strickland": "Strìcland", "Newbold": "Niùbold", "Manly": "Mènli", "Matthews": "Màtius", "Speculum": "Spèculum", "Friedman": "Frìdman", "Elizebeth": "Elìsabet", "Kraus": "Kràus", "Beinecke": "Bàineki", "Nill": "Nil", "Ethel": "Ètel", "Brumbaugh": "Brùmbo", "Dee": "Dì", "Kelley": "Kèlli", "Panofsky": "Panòfschi", "Tycho": "Tìco", "Brahe": "Brae", "Hodgins": "Hògins", "Guzy": "Gùzi", "Widemann": "Vìdeman", "Rauwolf": "Ràuvolf", "Leonhard": "Lèonard", "Zandbergen": "Zàndberghen", "Georg": "Ghèorg", "Johannes": "Iohànnes", "Marcus": "Màrcus", "Stefan": "Stèfan", "Robert": "Ròbert", "Edward": "Èduard", "John": "Gion", "William": "Uìlliam", "Erwin": "Èrvin", "Hans": "Hans", "Peter": "Pìter", "Anne": "Ann", "Lisa": "Lìsa", "Fagin": "Fèighin", "Davis": "Dèivis", "Greg": "Greg", "Folger": "Fòlger", "Shakespeare": "Scèikspir", "Washington": "Uòscington", "Library": "Làibreri", "Hall": "Hol", "The": "De", "Art": "Art", "Newspaper": "Niùspeiper", "Medievalists": "Midièvalists", "JSTOR": "Gèistor", "Daily": "Dèili", "NSA": "enne esse a", "MS": "emme esse", "Soho": "Sòho", "Square": "Scuèr", "Museum": "Miusìam", "British": "Brìtish", "Institute": "Ìnstitiut", "Chicago": "Cicàgo", "New": "Niù", "York": "Iòrk", "Mondragone": "Mondragóne", "Filarete": "Filarète", "Altemps": "Àltemps", "Sittico": "Sìttico", "Pennsylvania": "Pensilvània", "Andromeda": "Andròmeda", "Bacone": "Bacóne", "Ischia": "Ìschia", "Focus": "Fòcus", "Ehrle": "Èrle", "Franz": "Frànz", "Purple": "Pèrpol", "René": "Renè", "Bristol": "Brìstol", "Geographic": "Gèografic", "National": "Nèscional", "Averlino": "Averlìno", "Torresella": "Torresèlla", "Umberto": "Umbèrto", "Carl": "Carl", "Soviet": "Soviet", "Gandolfo": "Gandòlfo", "Brema": "Brèma", "Baviera": "Bavièra"}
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
