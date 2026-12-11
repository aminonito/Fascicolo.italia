FORMAT = "reel"
CASE = "FASCICOLO N. 059 · I GUERRIERI ETRUSCHI"
SCENES = [
 [("Un pollice di terracotta. Nel [1961|millenovecentosessantuno] fa crollare un tesoro del [Metropolitan|Metropòlitan] Museum di [New York.|Niù Iòrk.]", .3)],
 [("Dal [1915|millenovecentoquindici] il museo compra tre guerrieri etruschi in terracotta. Uno supera i due metri.", .3)],
 [("Ma non sono antichi: li hanno fatti la famiglia Riccardi e lo scultore Alfredo Fioravanti.", .3)],
 [("Senza un forno così grande, li cuociono a pezzi. Sembrano statue trovate in frantumi.", .3)],
 [("Nel [1960|millenovecentosessanta] le analisi trovano manganese nella vernice nera: gli Etruschi non lo usavano.", .3)],
 [("Nel [1961|millenovecentosessantuno] Fioravanti confessa al consolato americano e tira fuori il pollice che manca a una statua: combacia.", .3)],
 [("Il museo lo annuncia: sono falsi.", .3)],
 [("Storia completa, trenta minuti, su YouTube: cerca [Fascicolo|Fascìcolo] Italia e seguici.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
