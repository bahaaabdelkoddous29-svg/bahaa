from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .fasta import FastaRecord, read_fasta


@dataclass(slots=True)
class AMRGene:
    gene: str
    mechanism: str
    antibiotic_class: str
    sequence: str


def _parse_gene_metadata(record: FastaRecord) -> tuple[str, str, str]:
    """Parse metadata from FASTA header format: gene|mechanism|class."""
    parts = record.identifier.split("|")
    if len(parts) != 3:
        return record.identifier, "unknown", "unknown"
    return parts[0], parts[1], parts[2]


def load_amr_database(path: str | Path) -> list[AMRGene]:
    records = read_fasta(path)
    genes: list[AMRGene] = []
    for rec in records:
        gene, mechanism, abx_class = _parse_gene_metadata(rec)
        genes.append(
            AMRGene(
                gene=gene,
                mechanism=mechanism,
                antibiotic_class=abx_class,
                sequence=rec.sequence,
            )
        )
    return genes
