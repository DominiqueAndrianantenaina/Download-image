import os

def telecharge(name, debut, fin):
    for i in range(debut, fin+1):
        for j in range(1,200):
            commande = """wget -nd -H -p -A png,jpg -e robots=off "https://anime-sama.fr/s2/scans/{0}/{1}/{2}.jpg" -P {3}/{4}/""".format(name, i, j, name.replace(" ", ""), i)
            retour = os.system(commande)
            if retour!=0:
                print("ERREUR!!!!")
                break


if __name__ == "__main__":
    print("""
    Veuillez verifiez sur le site
    le titre du manga pour eviter des erreur.
    """)
    nom = input("Nom du manga:")
    chap = int(input("Chap:"))
    jusqu = int(input("Jusqu'à:"))
    telecharge(nom,chap, jusqu)

