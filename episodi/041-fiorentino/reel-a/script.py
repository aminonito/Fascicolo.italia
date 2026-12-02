FORMAT = "reel"
CASE = "FASCICOLO N. 041 · IL DIAMANTE SPARITO"
SCENES = [
 [("Un diamante giallo da [137|centotrentasette] carati sparisce alla fine della Grande guerra.", .05), ("Per più di cent'anni nessuno sa dove sia.", .3)],
 [("È il Fiorentino: dei Medici, poi degli Asburgo di Vienna.", .3)],
 [("Nel novembre del [1918|millenovecentodiciotto] i gioielli degli Asburgo partono per la Svizzera.", .05), ("Poi più niente: furto? Vendita? Taglio?", .3)],
 [("Nel [1940|millenovecentoquaranta] l'ex imperatrice Zita lo porta in Canada in una valigia, e lo lascia in una banca.", .3)],
 [("Segreto per cent'anni.", .05), ("Nel novembre del [2025|duemilaventicinque] gli eredi lo rivelano.", .3)],
 [("Ora l'Austria verifica se le spetta.", .05), ("E un patto del [1737|millesettecentotrentasette] voleva i tesori dei Medici a Firenze.", .3)],
 [("La storia completa è su YouTube:", .05), ("Fascicolo Italia.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
