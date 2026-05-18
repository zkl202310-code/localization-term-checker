import pandas as pd
from dataclasses import dataclass, field


@dataclass
class Term:
    source_cn: str
    approved_jp: str
    notes: str = ""


def parse_termbase(csv_path: str) -> list[Term]:
    df = pd.read_csv(csv_path, encoding="utf-8")
    terms = []
    for _, row in df.iterrows():
        terms.append(Term(
            source_cn=str(row["source_cn"]).strip(),
            approved_jp=str(row["approved_jp"]).strip(),
            notes=str(row.get("notes", "")).strip(),
        ))
    return terms
