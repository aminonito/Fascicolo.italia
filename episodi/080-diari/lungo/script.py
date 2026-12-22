STYLE = "fascicolo"
CASE = "FASCICOLO N. 080 · I DIARI CHE NON ERANO"
TITLE = "Il venditore di cimeli che scrisse a mano i diari di Hitler: pagati 9,3 milioni di marchi"
CH = ["INTRO", "1 · LA GERMANIA DEI CIMELI", "2 · I PROTAGONISTI", "3 · L'AEREO DI BÖRNERSDORF", "4 · LA FABBRICA DEI DIARI", "5 · L'ACQUISTO SEGRETO", "6 · LE PERIZIE", "7 · LO STORICO E L'ASTA", "8 · 25 APRILE 1983", "9 · IL CROLLO", "10 · IL PROCESSO", "11 · COSA È SUCCESSO DOPO", "12 · DOMANDE E LEZIONE", "IL VERDETTO"]
import re

def S(ch, text):
    """divide il testo in frasi (punto, punto di domanda, due punti) senza toccare le parentesi [display|parlato]"""
    from num2words import num2words
    parts = re.split(r"(\[[^\]]*\])", text)
    PRON = {'Fascicolo': 'Fascìcolo', 'Konrad Kujau': 'Kònrad Kùiau', 'Kujau': 'Kùiau', 'Gerd Heidemann': 'Ghèrd Hàidemann', 'Heidemann': 'Hàidemann', 'Stern': 'Stèrn', 'Löbau': 'Lèbau', 'Börnersdorf': 'Bèrnersdorf', 'Gundlfinger': 'Gùndlfinger', 'Junkers': 'Iùnkers', 'Hans Baur': 'Hans Bàur', 'Baur': 'Bàur', 'Martin Bormann': 'Màrtin Bòrman', 'Berchtesgaden': 'Berktesgàden', 'Schönwalde': 'Scènvalde', 'Heidenholz': 'Hàidenholts', 'Wilhelm Arndt': 'Vìlhelm Arnt', 'Arndt': 'Arnt', 'Fritz Stiefel': 'Frits Stìfel', 'Stiefel': 'Stìfel', 'Gruner und Jahr': 'Grùner und Iàr', 'Bertelsmann': 'Bèrtelsman', 'Manfred Fischer': 'Mànfred Fìscer', 'Peter Fischer': 'Pèter Fìscer', 'Konrad Fischer': 'Kònrad Fìscer', 'Fischer': 'Fìscer', 'Thomas Walde': 'Tòmas Vàlde', 'Walde': 'Vàlde', 'Peter Koch': 'Pèter Koc', 'Koch': 'Koc', 'Felix Schmidt': 'Fèlix Scmìt', 'Edith Lieblang': 'Èdit Lìblang', 'Lieblang': 'Lìblang', 'Max Domarus': 'Max Domàrus', 'Domarus': 'Domàrus', 'Max Frei-Sulzer': 'Max Frài Sùlzer', 'Ordway Hilton': 'Òrduei Hìlton', 'Hilton': 'Hìlton', 'Hugh Trevor-Roper': 'Hiù Trèvor Ròper', 'Trevor-Roper': 'Trèvor Ròper', 'Lord Dacre': 'Lord Dèiker', 'Rupert Murdoch': 'Rùpert Mùrdoc', 'Murdoch': 'Mùrdoc', 'Sunday Times': 'Sàndei Tàims', 'Times': 'Tàims', 'Newsweek': 'Niùsuik', 'David Irving': 'Dèivid Èrving', 'Irving': 'Èrving', 'Rudolf Hess': 'Rùdolf Hess', 'Kenneth Rendell': 'Kènnet Rèndel', 'Ditzingen': 'Dìtzinghen', 'Göring': 'Gèring', 'Carin Due': 'Càrin Due', 'Hermann': 'Hèrman', 'Friedrich Zimmermann': 'Frìdrih Tsìmmerman', 'Friedrich': 'Frìdrih', 'Frank Giles': 'Frènk Giàils', 'Bundesbank': 'Bùndesbank', 'Hoover Institution': 'Hùver Institiùscion', 'Stanford': 'Stènford', 'Selling Hitler': 'Sèlling Hìtler', 'Robert Harris': 'Ròbert Hàrris', 'Schtonk!': 'Stonk!', 'Commonwealth': 'Cómmonuelt', 'BBC': 'bi bi ci', 'Frei-Sulzer': 'Frài Sùlzer', 'Hitler': 'Hìtler', 'Wikipedia': 'Uikipèdia'}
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
