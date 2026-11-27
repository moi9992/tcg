import json
import random

with open("cartes_base1.json", "r", encoding="utf-8") as f:
    base_cartes = json.load(f)


def ouvrir_paquet():
    carte_rare = random.choice(base_cartes["rares"])
    carte_peu_communes = random.sample(base_cartes["peu_communes"], 3)
    carte_communes = random.sample(base_cartes["communes"], 5)
    energies = random.choices(base_cartes["energies"], k=2)

    paquet = carte_communes + carte_peu_communes + [carte_rare] + energies
    return paquet


mon_paquet = ouvrir_paquet()

for c in mon_paquet:
    print(c["name"], c["rarity"], c["id"])
