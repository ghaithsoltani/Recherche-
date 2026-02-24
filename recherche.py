from operateurs import et, ou, non
import re

class Recherche:
    def __init__(self, index, docs, tous):
        self.index = index
        self.docs = docs
        self.tous = tous

    def docs_terme(self, terme):
        return set(self.index.get(terme.lower().strip(), []))

    def parser(self, requete):
        r = requete.lower().strip()
        r = r.replace(" and ", " et ").replace(" or ", " ou ").replace(" not ", " non ")

        if r.startswith("not "):
            r = "non " + r[4:]

        if "(" in r:
            return self._par(r)

        if " ou " in r:
            return self._ou(r.split(" ou "))

        if " et " in r:
            return self._et(r.split(" et "))

        if r.startswith("non "):
            return non(self.tous, self.docs_terme(r[4:]))

        mots = r.split()
        return self._et(mots) if len(mots) > 1 else self.docs_terme(r)

    def _et(self, termes):
        if not termes:
            return set()

        resultat = self.docs_terme(termes[0])
        for t in termes[1:]:
            resultat = et(resultat, self.docs_terme(t))
        return resultat

    def _ou(self, termes):
        if not termes:
            return set()

        resultat = self.docs_terme(termes[0])
        for t in termes[1:]:
            resultat = ou(resultat, self.docs_terme(t))
        return resultat

    def _par(self, r):
        match = re.search(r"\(([^)]+)\)", r)
        if not match:
            return set()

        sous_expression = match.group(1)
        resultat_sous = self.parser(sous_expression)

        reste = r.replace(f"({sous_expression})", "___")

        if " et " in reste:
            parties = reste.split(" et ")
            resultat = resultat_sous
            for p in parties:
                if p.strip() != "___" and p.strip():
                    resultat = et(resultat, self.docs_terme(p.strip()))
            return resultat

        if " ou " in reste:
            parties = reste.split(" ou ")
            resultat = resultat_sous
            for p in parties:
                if p.strip() != "___" and p.strip():
                    resultat = ou(resultat, self.docs_terme(p.strip()))
            return resultat

        return resultat_sous