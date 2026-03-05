from __future__ import annotations
import re
import pandas as pd
from .utils import canonicalize_country

_NUM_RE = re.compile(r"[-+]?\d*\.?\d+")

def _to_float(x):
    if x is None:
        return None
    if isinstance(x, (int, float)):
        return float(x)
    s = str(x)
    m = _NUM_RE.search(s.replace(",", ""))
    if not m:
        return None
    return float(m.group(0))

def normalize_who(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["country_key"] = out["country"].map(canonicalize_country)

    keep = [
        "country", "country_key", "Code",
        "Cumulative_Confirmed", "Per_100000_Confirmed",
        "Cumulative_Deaths", "Per_100000_Deaths",
        "Total_Vaccinations_Per_100",
        "Total_Fully_Vacc_Per_100",
        "Total_Boosted_Per_100",
    ]
    cols = [c for c in keep if c in out.columns]
    out = out[cols]
    for c in cols:
        if c in ("country", "country_key", "Code"):
            continue
        out[c] = out[c].map(_to_float)
    return out

def normalize_cia(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["country_key"] = out["country"].map(canonicalize_country)

    # pick a small, useful subset that tends to exist across many countries
    wanted = [
        "Population",
        "Life expectancy",
        "Literacy",
        "Internet access",
        "Electricity access",
        "Improved Water",
        "Improved Sanitation",
        "Labor Agriculture",
        "Labor Industry",
        "Labor Services",
    ]
    cols = ["country", "country_key"] + [c for c in wanted if c in out.columns]
    out = out[cols]
    for c in cols:
        if c in ("country", "country_key"):
            continue
        out[c] = out[c].map(_to_float)
    return out

def join_who_cia(who_df: pd.DataFrame, cia_df: pd.DataFrame) -> pd.DataFrame:
    """
    Left-join WHO onto CIA via country_key.
    """
    merged = pd.merge(
        who_df,
        cia_df.drop(columns=["country"], errors="ignore"),
        on="country_key",
        how="inner",
        suffixes=("_who", "_cia"),
    )
    # keep a single human-readable country column
    merged = merged.rename(columns={"country_who": "country"})
    return merged
