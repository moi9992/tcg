import json
import os
import random

with open("cartes_base1.json", "r", encoding="utf-8") as f:
    base_cartes = json.load(f)

if os.path.exists("collection.json"):
    with open("collection.json", "r", encoding="utf-8") as f:
        collection = json.load(f)
else:
    collection = {}


def ouvrir_paquet():
    carte_rare = random.choice(base_cartes["rares"])
    carte_peu_communes = random.sample(base_cartes["peu_communes"], 3)
    carte_communes = random.sample(base_cartes["communes"], 5)
    energies = random.choices(base_cartes["energies"], k=2)

    paquet = carte_communes + carte_peu_communes + [carte_rare] + energies
    return paquet


def ajouter_a_collection(paquet):
    for c in paquet:
        print(c["id"])
        if c["id"] in collection:
            collection[c["id"]] += 1
        else:
            collection[c["id"]] = 1
    with open("collection.json", "w", encoding="utf-8") as f:
        json.dump(collection, f, ensure_ascii=False, indent=2)


def toutes_les_cartes():
    collection_cartes = (
        base_cartes["peu_communes"]
        + base_cartes["rares"]
        + base_cartes["communes"]
        + base_cartes["energies"]
    )
    return sorted(collection_cartes, key=numero_carte)


def numero_carte(carte):
    return int(carte["id"].split("-")[1])
