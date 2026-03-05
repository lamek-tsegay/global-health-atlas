from __future__ import annotations
import json
from pathlib import Path
import pandas as pd

def load_who_json(path: str | Path) -> pd.DataFrame:
    """
    WHO JSON is a dict keyed by country name -> metrics dict.
    """
    p = Path(path)
    data = json.loads(p.read_text())
    rows = []
    for country, metrics in data.items():
        row = {"country": country}
        row.update(metrics)
        rows.append(row)
    return pd.DataFrame(rows)

def load_cia_json(path: str | Path) -> pd.DataFrame:
    """
    CIA JSON is a dict keyed by country name -> indicators dict.
    Some indicators are numeric-as-strings.
    """
    p = Path(path)
    data = json.loads(p.read_text())
    rows = []
    for country, metrics in data.items():
        row = {"country": country}
        row.update(metrics)
        rows.append(row)
    return pd.DataFrame(rows)
