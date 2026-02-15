# AMR Vet Platform

Programme pour la médecine vétérinaire: plateforme de diagnostic moléculaire et outil d'analyse bio-informatique pour la détection des gènes de résistance antimicrobienne (AMR).

## Fonctionnalités
- Lecture de séquences FASTA d'échantillons cliniques vétérinaires.
- Chargement d'une base AMR de référence (FASTA annotée `gene|mechanism|class`).
- Détection automatique des gènes AMR avec seuils d'identité et de couverture.
- Génération d'un rapport CSV exploitable en laboratoire.

## Installation
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Utilisation
```bash
amr-vet sample.fasta --database data/amr_reference.fasta --output amr_report.csv
```

Exemple avec Python directement:
```bash
PYTHONPATH=src python -m amr_vet.cli sample.fasta
```

## Format de la base AMR
Exemple d'en-tête FASTA:
```text
>blaTEM-1|beta-lactamase|beta-lactamines
```

## Sortie
Le rapport CSV contient:
- `sample`
- `gene`
- `mechanism`
- `antibiotic_class`
- `identity`
- `coverage`
