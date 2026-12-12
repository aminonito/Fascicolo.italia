FORMAT = "reel"
CASE = "FASCICOLO N. 060 · LA MASCHERA DI FERRO"
SCENES = [
 [("Per [34|trentaquattro] anni un uomo passa da una prigione all'altra. Nessuno deve vedere il suo volto, né sentire la sua voce.", .3)],
 [("Estate del [1669,|milleseicentosessantanove,] Calais: arrestano un uomo registrato come [Eustache Dauger.|Ustàsc Dogè.]", .3)],
 [("Il ministro [Louvois|Luvuà] ordina più porte e silenzio assoluto.", .3)],
 [("Sempre lo stesso carceriere: Pinerolo, [Exilles,|Exìlles,] l'isola di Santa Margherita.", .3)],
 [("Nel [1698|milleseicentonovantotto] arriva alla Bastiglia con una maschera di velluto nero. Il ferro? Una leggenda di [Voltaire.|Voltèr.]", .3)],
 [("Muore il [19|diciannove] novembre [1703,|millesettecentotré,] sepolto come [Marchioly:|Markiòli:] quasi il nome di un conte italiano.", .3)],
 [("Fratello del re? Un servitore che sapeva troppo? Nessuno lo sa davvero.", .3)],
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
