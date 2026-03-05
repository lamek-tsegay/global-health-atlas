from pathlib import Path
import pandas as pd
from global_health_atlas.ingest import load_who_json, load_cia_json
from global_health_atlas.transform import normalize_who, normalize_cia, join_who_cia

ROOT = Path(__file__).resolve().parents[1]

def test_load_and_join():
    who_path = ROOT / "data" / "raw" / "who_covid_data_2022.json"
    cia_path = ROOT / "data" / "raw" / "cia_world_factbook_2022.json"
    who = normalize_who(load_who_json(who_path))
    cia = normalize_cia(load_cia_json(cia_path))
    merged = join_who_cia(who, cia)
    assert len(merged) > 50
    assert "Per_100000_Deaths" in merged.columns
