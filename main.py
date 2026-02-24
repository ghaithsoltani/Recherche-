import os
from index_util import IndexUtil
from recherche import Recherche
from interface import Interface
import recherche


def main():
    if not os.path.exists("TP2-Indexation-main"):
        print("Dossier TP2-Indexation-main introuvable")
        return

    idx = IndexUtil()

    if not idx.charger():
        idx.construire()

    if not idx.docs:
        print("Aucun document indexé !")
        return

    moteur = recherche.Recherche(idx.index, idx.docs, idx.tous)
    Interface(moteur).lancer()


if __name__ == "__main__":
    main()
#(DATA AND SCIENCE) AND 2GL
#(DATA AND SCIENCE) OR 2GL