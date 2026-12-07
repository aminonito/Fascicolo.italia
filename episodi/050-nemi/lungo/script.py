STYLE = "fascicolo"
CASE = "FASCICOLO N. 050 · LE NAVI DI NEMI"
TITLE = "Le navi lunghe 70 metri tirate fuori da un lago e bruciate in una notte"
CH = ["INTRO", "1 · IL LAGO DI DIANA", "2 · LE NAVI DELL'IMPERATORE", "3 · SUL FONDO", "4 · CINQUE SECOLI DI TENTATIVI", "5 · SVUOTARE UN LAGO", "6 · LE NAVI RIEMERGONO", "7 · IL MUSEO", "8 · LA NOTTE DEL 31 MAGGIO", "9 · CHI È STATO?", "10 · CHE COSA È RIMASTO", "11 · IL TAVOLINO DI NEW YORK", "12 · LE DOMANDE APERTE", "13 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Caligola': 'Calìgola', 'Nemi': 'Nèmi', 'Genzano': 'Genzàno', 'Ariccia': 'Arìccia', 'Ucelli': 'Ucèlli', 'Annesio': 'Annèsio', 'Fusconi': 'Fuscòni', 'Borghi': 'Bòrghi', 'Eliseo': 'Elisèo', 'Morpurgo': 'Morpùrgo', 'Ballio': 'Bàllio', 'Altamura': 'Altamùra', 'Paolucci': 'Paolùcci', 'Fioratti': 'Fioràtti', 'Bufalo': 'Bùfalo', 'Svetonio': 'Svetònio', 'Iside': 'Ìside', 'Prospero': 'Pròspero', 'Wikipedia': 'Uikipèdia', 'Discover': 'Discàver', 'Focus': 'Fòcus', 'Engramma': 'Engràmma', 'Smithsonian': 'Smitsònian', 'Newspaper': 'Niuspèiper', 'Manhattan': 'Manhàttan', 'Pallottino': 'Pallottìno', 'Iori': 'Iòri', 'Chicago': 'Shicàgo', 'Amusing': 'Amiùsing', 'Planet': 'Plànet', 'Ancient': 'Èinscient', 'Origins': 'Òriginz', 'Archaeology': 'Archeòlogi', 'Times': 'Taims', 'York': 'Iork', 'Helen': 'Èlen', 'Plinio': 'Plìnio', 'Medusa': 'Medùsa', 'Tullia': 'Tùllia', 'Remo': 'Rèmo', 'Elisabetta': 'Elisabètta', 'Flavio': 'Flàvio', 'Anzio': 'Ànzio', 'Corriere': 'Corrière', 'damnatio': 'dàmnazio', 'memoriae': 'memòrie', 'cold': 'còld', 'case': 'chèis', 'Angela': 'Àngela', 'Colonna': 'Colònna', 'Alberti': 'Albèrti', 'Associated': 'Assòsciated', 'Press': 'Près'}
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
