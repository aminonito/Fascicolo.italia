STYLE = "fascicolo"
CASE = "FASCICOLO N. 057 · IL CASO SINDONA"
TITLE = "Il banchiere che finse il proprio rapimento: 75 giorni"
CH = ["INTRO", "1 · L'ITALIA DEL BOOM", "2 · DA PATTI A MILANO", "3 · LE BANCHE", "4 · L'AMERICA", "5 · IL CROLLO", "6 · IL LIQUIDATORE", "7 · NEW YORK, 1979", "8 · LA SPARIZIONE", "9 · IL VIAGGIO", "10 · IL RITORNO", "11 · I PROCESSI", "12 · VOGHERA", "13 · LE DOMANDE APERTE", "14 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'New': 'Niù', 'York': 'Iòrc', 'York.': 'Iòrc.', 'York,': 'Iòrc,', 'Fascicolo': 'Fascìcolo', 'Sindona': 'Sindòna', 'Sindona,': 'Sindòna,', 'Sindona.': 'Sindòna.', 'Sindona:': 'Sindòna:', 'Franklin': 'Frànklin', 'National': 'Nèscional', 'Bank': 'Benk', 'Bank,': 'Benk,', 'Bank.': 'Benk.', 'Long': 'Long', 'Island,': 'Àiland,', 'Ambrosoli': 'Ambròsoli', 'Ambrosoli.': 'Ambròsoli.', 'Ambrosoli,': 'Ambròsoli,', 'Ambrosoli:': 'Ambròsoli:', 'Bonamico': 'Bonamìco', 'Bonamico.': 'Bonamìco.', 'Joseph': 'Giòsef', 'Miceli': 'Micèli', 'Crimi,': 'Crìmi,', 'Crimi': 'Crìmi', 'Voghera': 'Voghèra', 'Voghera,': 'Voghèra,', 'Voghera.': 'Voghèra.', 'Laurence': 'Lòrens', 'Tisch.': 'Tisc.', 'Federal': 'Fèderal', 'Reserve,': 'Risèrv,', 'Manhattan.': 'Manhàttan.', 'holding': 'hòlding', 'holding.': 'hòlding.', 'Patti': 'Pàtti', 'Patti,': 'Pàtti,', 'Andreotti.': 'Andreòtti.', 'Atene.': 'Atène.', 'Atene,': 'Atène,', 'Puglia.': 'Pùglia.', 'Puglia,': 'Pùglia,', 'Puglia': 'Pùglia', 'Assise': 'Assìse', 'Domani,': 'Domàni,', 'Pavia,': 'Pavìa,'}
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
