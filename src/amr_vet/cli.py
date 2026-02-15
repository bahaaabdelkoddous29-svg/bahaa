from __future__ import annotations

import argparse
import csv
from pathlib import Path

from .amr_db import load_amr_database
from .detector import DetectionHit, detect_amr_genes
from .fasta import read_fasta


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="amr-vet",
        description=(
            "Plateforme de diagnostic moléculaire vétérinaire pour détecter des gènes AMR "
            "à partir de séquences FASTA."
        ),
    )
    parser.add_argument("sample_fasta", type=Path, help="FASTA de l'échantillon vétérinaire")
    parser.add_argument(
        "--database",
        type=Path,
        default=Path("data/amr_reference.fasta"),
        help="Base de référence AMR au format FASTA",
    )
    parser.add_argument("--min-identity", type=float, default=0.85, help="Seuil d'identité [0-1]")
    parser.add_argument("--min-coverage", type=float, default=0.70, help="Seuil de couverture [0-1]")
    parser.add_argument("--output", type=Path, default=Path("amr_report.csv"), help="Rapport CSV")
    return parser


def write_report(path: Path, hits: list[DetectionHit]) -> None:
    headers = ["sample", "gene", "mechanism", "antibiotic_class", "identity", "coverage"]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(headers)
        for hit in hits:
            writer.writerow(
                [
                    hit.sample,
                    hit.gene,
                    hit.mechanism,
                    hit.antibiotic_class,
                    f"{hit.identity:.3f}",
                    f"{hit.coverage:.3f}",
                ]
            )


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    sample_records = read_fasta(args.sample_fasta)
    amr_db = load_amr_database(args.database)
    hits = detect_amr_genes(
        sample_records,
        amr_db,
        min_identity=args.min_identity,
        min_coverage=args.min_coverage,
    )

    write_report(args.output, hits)
    print(f"Analyse terminée: {len(hits)} gène(s) AMR détecté(s). Rapport: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
