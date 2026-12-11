STYLE = "fascicolo"
CASE = "FASCICOLO N. 058 · IL CASO GULOTTA"
TITLE = "Il muratore di 18 anni che passò 22 anni in carcere da innocente"
CH = ["INTRO", "1 · ALCAMO, 1976", "2 · LA NOTTE DELLA CASERMETTA", "3 · LE PRIME PISTE", "4 · L'UOMO CON DUE PISTOLE", "5 · LA NOTTE DELLE FIRME", "6 · I QUATTRO ACCUSATI", "7 · NOVE PROCESSI", "8 · IN CARCERE", "9 · IL CARABINIERE CHE PARLA", "10 · LA REVISIONE", "11 · IL RISARCIMENTO", "12 · LE DOMANDE APERTE", "13 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Gulotta': 'Gulòtta', 'Gulotta,': 'Gulòtta,', 'Gulotta.': 'Gulòtta.', 'Gulotta?': 'Gulòtta?', 'Alcamo': 'Àlcamo', 'Alcamo,': 'Àlcamo,', 'Alcamo.': 'Àlcamo.', 'Alcamo?': 'Àlcamo?', 'Apuzzo': 'Apùzzo', 'Falcetta': 'Falcétta', 'Falcetta,': 'Falcétta,', 'Falcetta.': 'Falcétta.', 'Olino': 'Olìno', 'Olino.': 'Olìno.', 'Olino,': 'Olìno,', 'Partinico': 'Partìnico', 'Castelvetrano,': 'Castelvetràno,', 'Reggio': 'Règgio', 'Alkamar.': 'Àlkamar.', 'Alkamar': 'Àlkamar', 'Alkamar:': 'Àlkamar:', 'Impastato.': 'Impastàto.', 'Impastato': 'Impastàto', 'Zuncheddu,': 'Zunchèddu,', 'Badalamenti.': 'Badalaménti.', 'Gimignano,': 'Gimignàno,', 'Gimignano.': 'Gimignàno.', 'Valdelsa': 'Valdèlsa', 'Biondo,': 'Biòndo,', 'Chiarelettere.': 'Chiarelèttere.', 'Gladio,': 'Glàdio,', 'Cinisi,': 'Cìnisi,', 'Cinisi': 'Cìnisi', 'Vesco': 'Vésco', 'Vesco,': 'Vésco,', 'Vesco.': 'Vésco.', 'Nato': 'Nàto', 'Libia,': 'Lìbia,', 'Russo': 'Rùsso', 'Russo.': 'Rùsso.', 'Russo,': 'Rùsso,'}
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
