from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class FastaRecord:
    """Simple FASTA record."""

    identifier: str
    description: str
    sequence: str


def read_fasta(path: str | Path) -> list[FastaRecord]:
    """Read FASTA records from a file."""
    path = Path(path)
    records: list[FastaRecord] = []
    current_id: str | None = None
    current_desc = ""
    chunks: list[str] = []

    with path.open("r", encoding="utf-8") as handle:
        for raw_line in handle:
            line = raw_line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if current_id is not None:
                    records.append(
                        FastaRecord(
                            identifier=current_id,
                            description=current_desc,
                            sequence="".join(chunks).upper(),
                        )
                    )
                header = line[1:].strip()
                parts = header.split(maxsplit=1)
                current_id = parts[0]
                current_desc = parts[1] if len(parts) > 1 else ""
                chunks = []
            else:
                chunks.append(line)

    if current_id is not None:
        records.append(
            FastaRecord(
                identifier=current_id,
                description=current_desc,
                sequence="".join(chunks).upper(),
            )
        )
    return records
