from datetime import datetime
import copy

class ValidationMixin:
    def valider(self):
        if not self.titre or not self.titre.strip():
            raise ValueError("Le titre est obligatoire")

class HistoriqueMixin:
    def __init__(self):
        self.historique = []

    def enregistrer_historique(self, ancienne_description):
        self.historique.append((datetime.now(), copy.copy(ancienne_description)))

    def afficher_historique(self):
        for d, desc in self.historique:
            print(d, "->", desc)

class JournalisationMixin:
    def journaliser(self, action):
        print(f"[Journal] {datetime.now()} : {action}")

class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre, description):
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()
        HistoriqueMixin.__init__(self)
        self.valider()
        self.journaliser("Création de la tâche")

    def mettre_a_jour(self, nouvelle_description):
        self.journaliser("Modification")
        self.enregistrer_historique(self.description)
        self.description = nouvelle_description

if __name__ == "__main__":
    t = Tache("Rapport", "Version 1")
    t.mettre_a_jour("Version 2")
    t.mettre_a_jour("Version finale")

    t.afficher_historique()
