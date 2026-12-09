"""Vérifie que l'environnement du projet est correctement installé.

Première commande à lancer après l'installation (voir README) :

    python src/check_env.py

Le script :
  1. affiche la version de Python ;
  2. importe chaque dépendance du projet et affiche sa version ;
  3. vérifie la présence des dossiers attendus ;
  4. vérifie que Git ignore bien les courriels bruts (data/, *.eml).

Code de sortie : 0 si tout est correct, 1 sinon.
"""

from __future__ import annotations

import importlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

MIN_PYTHON = (3, 10)

# nom affiché -> nom du module à importer
DEPENDANCES = {
    "pandas": "pandas",
    "numpy": "numpy",
    "scikit-learn": "sklearn",
    "imbalanced-learn": "imblearn",
    "joblib": "joblib",
    "beautifulsoup4": "bs4",
    "tldextract": "tldextract",
    "nltk": "nltk",
    "matplotlib": "matplotlib",
    "seaborn": "seaborn",
}

DOSSIERS = ["data", "models", "notebooks", "reports", "src"]

# Chemins fictifs qui DOIVENT être ignorés par Git (aucun fichier n'est créé).
DOIVENT_ETRE_IGNORES = ["data/raw/exemple.eml", "data/processed/emails.csv", "exemple.eml"]


def verifier_python() -> bool:
    ok = sys.version_info >= MIN_PYTHON
    statut = "OK " if ok else "ERR"
    print(f"[{statut}] Python {sys.version.split()[0]} (minimum {MIN_PYTHON[0]}.{MIN_PYTHON[1]})")
    return ok


def verifier_dependances() -> bool:
    tout_ok = True
    for nom, module in DEPENDANCES.items():
        try:
            mod = importlib.import_module(module)
            version = getattr(mod, "__version__", "version inconnue")
            print(f"[OK ] {nom:<17} {version}")
        except ImportError as exc:
            tout_ok = False
            print(f"[ERR] {nom:<17} non importable ({exc})")
    # Module standard utilisé pour lire les .eml (feuille de route §3)
    import email.parser  # noqa: F401  (vérifie juste l'import)

    print("[OK ] email.parser      bibliothèque standard")
    return tout_ok


def verifier_dossiers() -> bool:
    tout_ok = True
    for dossier in DOSSIERS:
        present = (ROOT / dossier).is_dir()
        tout_ok &= present
        print(f"[{'OK ' if present else 'ERR'}] dossier {dossier}/")
    return tout_ok


def verifier_gitignore() -> bool:
    try:
        res = subprocess.run(
            ["git", "check-ignore", *DOIVENT_ETRE_IGNORES],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
    except FileNotFoundError:
        print("[ ? ] git introuvable : vérification du .gitignore ignorée")
        return True
    ignores = set(res.stdout.split())
    tout_ok = True
    for chemin in DOIVENT_ETRE_IGNORES:
        ok = chemin in ignores
        tout_ok &= ok
        print(f"[{'OK ' if ok else 'ERR'}] ignoré par Git : {chemin}")
    return tout_ok


def main() -> int:
    print(f"Racine du projet : {ROOT}\n")
    resultats = [
        verifier_python(),
        verifier_dependances(),
        verifier_dossiers(),
        verifier_gitignore(),
    ]
    print()
    if all(resultats):
        print("Environnement prêt.")
        return 0
    print("Environnement incomplet : voir les lignes [ERR] ci-dessus.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
