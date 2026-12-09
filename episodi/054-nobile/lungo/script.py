STYLE = "fascicolo"
CASE = "FASCICOLO N. 054 · LA TENDA ROSSA"
TITLE = "L'uomo salvato per primo dal ghiaccio e accusato per 16 anni"
CH = ["INTRO", "1 · L'INGEGNERE", "2 · IL NORGE", "3 · IL DIRIGIBILE ITALIA", "4 · VERSO IL POLO", "5 · 25 MAGGIO 1928", "6 · LA TENDA ROSSA", "7 · L'SOS", "8 · IL PRIMO A PARTIRE", "9 · IL ROMPIGHIACCIO", "10 · L'ACCUSA", "11 · GLI ANNI LONTANI", "12 · IL NOME RESTITUITO", "13 · LE DOMANDE APERTE", "14 · LA LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Amundsen': 'Àmundsen', 'Amundsen,': 'Àmundsen,', 'Ellsworth': 'Èlsuort', 'Ellsworth,': 'Èlsuort,', 'Lundborg': 'Lùndborg', 'Lundborg,': 'Lùndborg,', 'Malmgren': 'Màlmgren', 'Malmgren,': 'Màlmgren,', 'Krassin': 'Kràssin', 'Krassin,': 'Kràssin,', 'Schmidt': 'Shmìt', 'Schmidt,': 'Shmìt,', 'Nikolaj': 'Nikolài', 'Ny-Ålesund': 'Ni Òlesund', 'Ny-Ålesund.': 'Ni Òlesund.', 'Vadsø': 'Vàdso', 'Vadsø,': 'Vàdso,', 'Stolp': 'Stòlp', 'Stolp,': 'Stòlp,', 'Běhounek': 'Bièhounek', 'Běhounek,': 'Bièhounek,', 'František': 'Frantìscek', 'Trojani': 'Troiàni', 'Trojani.': 'Troiàni.', 'Teller': 'Tèller', 'Teller,': 'Tèller,', 'Latham': 'Làtam', 'Vokhma': 'Vòkma', 'Vokhma,': 'Vòkma,', 'Malygin': 'Malìghin', 'Malygin:': 'Malìghin:', 'Lewis': 'Lùis', 'Chicago': 'Scicàgo', 'Chicago,': 'Scicàgo,', 'Britannica': 'Britànnica', 'Britannica,': 'Britànnica,', 'Wikipedia': 'Uikipèdia', 'Wikipedia,': 'Uikipèdia,', 'History': 'Hìstori', 'Today': 'Tudèi', 'Today,': 'Tudèi,', 'Harvard': 'Hàrvard', 'Akron': 'Èkron', 'Akron,': 'Èkron,', 'Norge': 'Nòrghe', 'Norge,': 'Nòrghe,', 'Norge.': 'Nòrghe.', 'Fokker': 'Fòkker', 'Byrd': 'Bèrd', 'Floyd': 'Flòid', 'Bennett,': 'Bènnet,', 'Roald': 'Ròald', 'Lincoln': 'Lìncoln', 'Einar': 'Èinar', 'Manoja,': 'Manòia,', 'MeteoWeb': 'Mèteo Uèb', 'MeteoWeb,': 'Mèteo Uèb,', 'MeteoWeb:': 'Mèteo Uèb:', 'American': 'Amèrican', 'Heritage': 'Hèritage', 'Pulham': 'Pùlam', 'Svalbard': 'Svàlbard', 'Svalbard,': 'Svàlbard,', 'Svalbard.': 'Svàlbard.', 'Uppsala': 'Ùppsala', 'Søre': 'Sòre', 'Russøya,': 'Rùssoia,', 'Ohio.': 'Òhaio.', 'Illinois,': 'Illinòis,', 'University.': 'Iunivèrsiti.', 'Tromsø': 'Tròmso', 'Pomerania,': 'Pomerània,', 'Transpolar': 'Transpòlar', 'Kara': 'Kàra', 'Pio': 'Pìo', 'SOS': 'esse o esse', 'SOS,': 'esse o esse,'}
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
