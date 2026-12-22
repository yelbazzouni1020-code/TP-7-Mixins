from datetime import datetime


class ValidationMixin:
    def __setattr__(self, nom, valeur):
        if nom == "titre" and (not isinstance(valeur, str) or not valeur.strip()):
            raise ValueError("Le titre est obligatoire.")
        super().__setattr__(nom, valeur)


class HistoriqueMixin:
    def enregistrer_version(self, ancienne_valeur):
        if not hasattr(self, "historique"):
            self.historique = []
        self.historique.append((datetime.now(), ancienne_valeur))


class JournalisationMixin:
    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")


class Tâche(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre, description):
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()
        self.historique = []
        self.journaliser(f"Création de la tâche '{self.titre}'")

    def mettre_a_jour(self, description):
        self.enregistrer_version(self.description)
        self.description = description
        self.journaliser(f"Modification de la tâche '{self.titre}'")

    def afficher_historique(self):
        if not self.historique:
            print("Aucune ancienne version.")
        for date, ancienne_description in self.historique:
            print(f"{date} : {ancienne_description}")


if __name__ == "__main__":
    tache = Tâche("Rapport", "Rédiger le plan")
    tache.mettre_a_jour("Rédiger l'introduction")
    tache.mettre_a_jour("Relire le document")
    tache.afficher_historique()

    try:
        Tâche("", "Sans titre")
    except ValueError as e:
        print("Erreur:", e)