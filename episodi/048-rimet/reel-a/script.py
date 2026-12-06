FORMAT = "reel"
CASE = "FASCICOLO N. 048 · LA COPPA RIMET"
SCENES = [
 [("Durante la guerra la coppa del mondo di calcio finisce, secondo il racconto più diffuso, in una scatola da scarpe sotto un letto, a Roma.", .3)],
 [("La nasconde un dirigente della Federcalcio, Ottorino [Barassi,|Baràssi,] perché i tedeschi non la trovino. E non la trovano.", .3)],
 [("Nel [1966|millenovecentosessantasei] viene rubata a Londra, e arriva una richiesta di riscatto. Dopo sette giorni la ritrova un cane, [Pickles,|Pìkols,] avvolta nei giornali.", .3)],
 [("Nel [1970|millenovecentosettanta] il Brasile la vince per la terza volta, e la tiene per sempre.", .3)],
 [("Nel [1983,|millenovecentottantatré,] a Rio, la copia è in cassaforte e l'originale in vetrina. Rubano l'originale.", .3)],
 [("Ci sono condanne, ma la coppa non è mai stata ritrovata.", .3)],
 [("La storia completa, di circa trenta minuti, è su YouTube: cerca Fascicolo Italia e seguici.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
