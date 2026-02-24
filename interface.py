import tkinter as tk
from tkinter import scrolledtext, messagebox


class Interface:
    def __init__(self, moteur):
        self.m = moteur
        self.f = tk.Tk()
        self.f.title("TP3 - Recherche Booléenne")
        self.f.geometry("800x600")
        self.creer_interface()

    def creer_interface(self):
        tk.Label(
            self.f,
            text="Recherche Booléenne",
            font=("Arial", 18, "bold")
        ).pack(pady=10)

        cadre = tk.Frame(self.f)
        cadre.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        tk.Label(cadre, text="Requête :").pack(anchor=tk.W)

        self.entree = tk.Entry(cadre, font=("Arial", 12))
        self.entree.pack(fill=tk.X, pady=5)
        self.entree.bind("<Return>", lambda e: self.rechercher())

        boutons = tk.Frame(cadre)
        boutons.pack(fill=tk.X, pady=5)

        tk.Button(boutons, text="Chercher", command=self.rechercher).pack(side=tk.LEFT, padx=2)
        tk.Button(boutons, text="Effacer", command=self.effacer).pack(side=tk.LEFT, padx=2)

        tk.Label(
            cadre,
            text="Ex: data ET mining | (data OU mining) ET text",
            fg="gray"
        ).pack(anchor=tk.W, pady=5)

        tk.Label(cadre, text="Résultats :").pack(anchor=tk.W)

        self.texte = scrolledtext.ScrolledText(
            cadre,
            wrap=tk.WORD,
            font=("Courier", 10),
            height=20
        )
        self.texte.pack(fill=tk.BOTH, expand=True, pady=5)

        self.status = tk.Label(
            self.f,
            text=f"Prêt - {len(self.m.docs)} documents",
            relief=tk.SUNKEN,
            anchor=tk.W
        )
        self.status.pack(side=tk.BOTTOM, fill=tk.X)

    def effacer(self):
        self.entree.delete(0, tk.END)
        self.texte.delete(1.0, tk.END)

    def rechercher(self):
        requete = self.entree.get().strip()

        if not requete:
            messagebox.showwarning("Attention", "Entrez une requête")
            return

        self.texte.delete(1.0, tk.END)

        try:
            resultats = self.m.parser(requete)

            self.texte.insert(
                tk.END,
                f"Requête : {requete}\n"
                + "=" * 40
                + f"\n{len(resultats)} résultat(s)\n\n"
            )

            if resultats:
                for i, doc_id in enumerate(sorted(resultats), 1):
                    self.texte.insert(
                        tk.END,
                        f"{i:2d}. {self.m.docs[doc_id]}\n"
                    )
            else:
                self.texte.insert(tk.END, "Aucun résultat trouvé")

            self.status.config(text=f"{len(resultats)} résultat(s)")

        except Exception as e:
            self.texte.insert(tk.END, "Erreur dans la requête")

    def lancer(self):
        self.f.mainloop()