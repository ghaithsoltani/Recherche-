import os
import pickle
from glob import glob



class IndexUtil:
    def __init__(self):
        self.index = {}
        self.docs = {}
        self.tous = set()

    def construire(self, dossier="TP2-Indexation-main"):
        import sys
        sys.path.append(dossier)

        from etape1_pdf import extract_words
        from etape2_stopwords import remove_stopwords

        # Supprimer ancien index
        if os.path.exists("index.pkl"):
            os.remove("index.pkl")

        fichiers = glob(f"{dossier}/pdfs-main/*.pdf")
        if not fichiers:
            for p in [f"{dossier}/*.pdf", "pdfs-main/*.pdf", "*.pdf"]:
                fichiers = glob(p)
                if fichiers:
                    break

        if not fichiers:
            return

        i = 0
        for f in fichiers:
            try:
                mots = remove_stopwords(extract_words(f))
                if mots:
                    self.docs[i] = os.path.basename(f)
                    for t in set(mots):
                        self.index.setdefault(t, []).append(i)
                    i += 1
            except:
                pass

        self.tous = set(self.docs.keys())

        with open("index.pkl", "wb") as f:
            pickle.dump((self.index, self.docs, self.tous), f)

    def charger(self):
        if os.path.exists("index.pkl"):
            with open("index.pkl", "rb") as f:
                self.index, self.docs, self.tous = pickle.load(f)
            return True
        return False