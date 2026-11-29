FORMAT = "reel"
CASE = "FASCICOLO N. 035 · IL FURTO DEL SANTO"
SCENES = [
 [("Primavera del [1087.|milleottantasette.]", .05), ("Sessantadue marinai di Bari partono con tre navi per prendere un santo.", .05), ("Quel santo, secoli dopo, diventerà Babbo Natale.", .3)],
 [("È Nicola, vescovo di Myra, oggi Demre, in Turchia.", .05), ("La tomba è custodita dai monaci, in una terra passata ai turchi.", .3)],
 [("Ed è una corsa: anche i veneziani le vogliono.", .3)],
 [("A Myra i monaci rifiutano l'oro offerto.", .05), ("I marinai rompono la tomba, prendono le ossa e ripartono.", .3)],
 [("Il [9|nove] maggio [1087|milleottantasette] arrivano a Bari.", .05), ("Nel [1089|milleottantanove] papa Urbano secondo le depone nella nuova chiesa.", .3)],
 [("Intorno al [1100|millecento] i veneziani prendono i frammenti rimasti.", .05), ("E da San Nicola, attraverso il Sinterklaas olandese, nasce Santa Claus.", .3)],
 [("Per Bari fu una traslazione. Per Myra, un furto.", .1), ("La storia completa è su YouTube:", .05), ("Fascicolo Italia.", .2)],
]
HEADERS = [""] * len(SCENES)
import re
def tokens(cl):
    out = []
    for m in re.finditer(r"\[([^|\]]*)\|([^\]]*)\]|(\S+)", cl):
        if m.group(3): out.append((m.group(3), m.group(3)))
        else: out.append((m.group(1), m.group(2)))
    return out
