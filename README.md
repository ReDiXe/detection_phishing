# Détection des courriels de phishing — projet M1

Prototype de recherche qui prend en entrée un courriel sauvegardé (`.eml`), le classe comme **légitime** ou **phishing**, puis indique les éléments qui ont pesé dans sa décision.

> Exemple de sortie visée : *« Phishing — score estimé : 0,94. Indices détectés : formulation urgente, domaine du lien différent du texte affiché. »*
> Le score est une estimation du modèle, pas une preuve qu'un message est malveillant.

**Question de recherche.** Quelles caractéristiques permettent de distinguer les courriels légitimes des courriels de phishing, et comment expliquer les prédictions du modèle ?

Ce dépôt n'est **pas** un filtre de messagerie déployé : c'est un prototype évalué sur des corpus publics ou anonymisés.

## État d'avancement

| Étape | Contenu | État |
|---|---|---|
| 1 | Cadrage, dépôt, environnement reproductible |  terminé |
| 2 | Choix et inventaire des corpus |  à venir |
| 3 | Lecture des courriels, construction du jeu de données |  |
| 4 | Découpage train / validation / test sans fuite |  |
| 5 | Modèle de référence TF-IDF + régression logistique |  |
| 6 | Caractéristiques structurées, comparaison de deux modèles |  |
| 7 | Erreurs, explicabilité (LIME/SHAP), robustesse |  |
| 8 | Démonstration et finalisation |  |

## Installation

Prérequis : **Python ≥ 3.10** (développé avec 3.11.9) et **Git**. Tout s'exécute localement, sans service cloud.

```powershell
git clone <url-du-depot> phishing-m1
cd phishing-m1

# 1. Créer et activer l'environnement isolé
python -m venv .venv
.\.venv\Scripts\Activate.ps1        # Windows PowerShell
# source .venv/bin/activate         # Linux / macOS

# 2. Installer les dépendances aux versions figées
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

> Si PowerShell refuse d'activer l'environnement (« l'exécution de scripts est désactivée »), lancer une fois :
> `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`

## Premières commandes

```powershell
# Vérifier l'installation : Python, dépendances, dossiers, et que Git ignore bien les courriels bruts
python src/check_env.py
```

Sortie attendue : une ligne `[OK ]` par vérification puis `Environnement prêt.` (code de sortie 0). Toute ligne `[ERR]` indique ce qui manque.

Les commandes du pipeline seront ajoutées au fil des étapes :

```text
python src/inspect_corpus.py    # Étape 2 — inventaire des corpus
python src/build_dataset.py     # Étape 3 — data/processed/emails.csv
python src/split_data.py        # Étape 4 — partitions et contrôle de fuite
python src/train_baseline.py    # Étape 5 — TF-IDF + régression logistique
python src/evaluate.py          # Étape 5 — métriques et matrice de confusion
python src/train_models.py      # Étape 6 — comparaison des modèles
python src/explain.py           # Étape 7 — explications LIME/SHAP
```

## Organisation du dépôt

```text
.
├── data/            # données locales, IGNORÉES par Git (corpus bruts, emails.csv, partitions)
├── models/          # modèles sauvegardés (ignorés sauf exception)
├── notebooks/       # exploration seulement
├── reports/         # note de cadrage, planning, rapports, figures
│   ├── note_de_cadrage.docx
│   └── planning.md
├── src/             # scripts du pipeline
│   └── check_env.py
├── requirements.txt # versions figées (pip freeze)
└── README.md
```

## Règles de sécurité et de confidentialité

- Aucun courriel brut (`.eml`, `.mbox`, archives) n'est versionné : `data/` est ignoré par Git, et `check_env.py` le vérifie.
- Les URL ne sont **jamais visitées** et les pièces jointes **jamais ouvertes** : analyse statique uniquement.
- Seuls des corpus publics à licence vérifiée sont utilisés ; adresses et identifiants personnels sont anonymisés.
- Aucun vrai courriel de phishing n'est envoyé ni utilisé hors du cadre de l'expérimentation.

## Mettre à jour les dépendances

Après avoir installé un nouveau paquet dans le `venv` :

```powershell
python -m pip freeze | Out-File -Encoding utf8 requirements.txt   # PowerShell
# python -m pip freeze > requirements.txt                          # Linux / macOS
```

(Sous Windows PowerShell 5.1, `>` seul écrit en UTF-16 : préférer `Out-File -Encoding utf8`.)

puis commiter `requirements.txt` en indiquant dans le message de commit pourquoi le paquet a été ajouté.

## Auteur

Projet réalisé par Reda Sebaaoui.

Encadrement : Mounia ZAYDI <mounia.zaydi@junia.com>


