from __future__ import annotations
import re

_ALIAS = {
    "united states of america": "united states",
    "russian federation": "russia",
    "iran (islamic republic of)": "iran",
    "bolivia (plurinational state of)": "bolivia",
    "venezuela (bolivarian republic of)": "venezuela",
    "korea, republic of": "south korea",
    "republic of korea": "south korea",
    "korea, democratic people's republic of": "north korea",
    "lao people's democratic republic": "laos",
    "viet nam": "vietnam",
    "syrian arab republic": "syria",
    "türkiye": "turkey",
    "united republic of tanzania": "tanzania",
    "côte d’ivoire": "cote d'ivoire",
    "côte d'ivoire": "cote d'ivoire",
    "brunei darussalam": "brunei",
    "congo": "republic of the congo",
    "congo (democratic republic of the)": "democratic republic of the congo",
}

def canonicalize_country(name: str) -> str:
    """
    Canonicalize country names so different sources can be joined more reliably.

    Steps:
      1) lowercase
      2) apply alias table for common mismatches
      3) strip punctuation + collapse whitespace
    """
    if name is None:
        return ""
    s = name.strip().lower()
    s = _ALIAS.get(s, s)
    s = re.sub(r"[^a-z0-9\s']", " ", s)  # keep apostrophes for names like cote d'ivoire
    s = re.sub(r"\s+", " ", s).strip()
    return s
