import json

import requests

communes = []
peu_communes = []
rares = []
energies = []


carte = requests.get("https://api.tcgdex.net/v2/fr/sets/base1")
carte_complete = carte.json()
adresse_fixe = "api.tcgdex.net/v2/fr/sets/base1"

for c in carte_complete["cards"]:
    adresse_carte = "https://" + adresse_fixe + "/" + c["localId"]
    reponse_carte = requests.get(adresse_carte)
    fiche_carte = reponse_carte.json()
    carte_simple = {
        "name": fiche_carte["name"],
        "rarity": fiche_carte["rarity"],
        "image": fiche_carte["image"],
        "id": fiche_carte["id"],
    }
    if fiche_carte["category"] == "Énergie" and fiche_carte["energyType"] == "De base":
        energies.append(carte_simple)
    elif fiche_carte["rarity"] == "Commune":
        communes.append(carte_simple)
    elif fiche_carte["rarity"] == "Peu Commune":
        peu_communes.append(carte_simple)
    elif fiche_carte["rarity"] == "Rare":
        rares.append(carte_simple)

base_carte = {
    "communes": communes,
    "peu_communes": peu_communes,
    "rares": rares,
    "energies": energies,
}

with open("cartes_base1.json", "w", encoding="utf-8") as f:
    json.dump(base_carte, f, ensure_ascii=False, indent=2)

print(len(communes))
print(len(peu_communes))
print(len(rares))
print(len(energies))
