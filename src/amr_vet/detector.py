from __future__ import annotations

from dataclasses import dataclass
from difflib import SequenceMatcher

from .amr_db import AMRGene
from .fasta import FastaRecord

_COMPLEMENT = str.maketrans("ACGTN", "TGCAN")


@dataclass(slots=True)
class DetectionHit:
    sample: str
    gene: str
    mechanism: str
    antibiotic_class: str
    identity: float
    coverage: float


def reverse_complement(seq: str) -> str:
    return seq.translate(_COMPLEMENT)[::-1]


def similarity_ratio(a: str, b: str) -> float:
    return SequenceMatcher(a=a, b=b).ratio()


def _best_orientation_match(contig: str, gene_seq: str) -> tuple[float, float]:
    """Return best identity and coverage for both strands."""
    direct = similarity_ratio(contig, gene_seq)
    rev = similarity_ratio(reverse_complement(contig), gene_seq)
    identity = max(direct, rev)
    coverage = min(len(contig), len(gene_seq)) / max(len(contig), len(gene_seq))
    return identity, coverage


def detect_amr_genes(
    sample_records: list[FastaRecord],
    amr_genes: list[AMRGene],
    min_identity: float = 0.85,
    min_coverage: float = 0.70,
) -> list[DetectionHit]:
    hits: list[DetectionHit] = []

    for record in sample_records:
        for gene in amr_genes:
            identity, coverage = _best_orientation_match(record.sequence, gene.sequence)
            if identity >= min_identity and coverage >= min_coverage:
                hits.append(
                    DetectionHit(
                        sample=record.identifier,
                        gene=gene.gene,
                        mechanism=gene.mechanism,
                        antibiotic_class=gene.antibiotic_class,
                        identity=identity,
                        coverage=coverage,
                    )
                )

    hits.sort(key=lambda h: (h.sample, -h.identity, h.gene))
    return hits
