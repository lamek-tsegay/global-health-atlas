from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd

from .ingest import load_who_json, load_cia_json
from .transform import normalize_who, normalize_cia, join_who_cia
from .analyze import correlation_report

def cmd_build(args: argparse.Namespace) -> int:
    who = normalize_who(load_who_json(args.who))
    cia = normalize_cia(load_cia_json(args.cia))
    merged = join_who_cia(who, cia)

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    merged.to_csv(out, index=False)
    print(f"wrote merged csv: {out} (rows={len(merged)})")
    return 0

def cmd_analyze(args: argparse.Namespace) -> int:
    df = pd.read_csv(args.csv)
    correlation_report(df, args.report, args.heatmap)
    print(f"wrote report: {args.report}")
    print(f"wrote heatmap: {args.heatmap}")
    return 0

def main() -> int:
    p = argparse.ArgumentParser(prog="health-atlas", description="Global Health Atlas ETL + analytics CLI")
    sub = p.add_subparsers(dest="cmd", required=True)

    b = sub.add_parser("build", help="Build merged dataset CSV from raw JSON sources")
    b.add_argument("--who", default="data/raw/who_covid_data_2022.json")
    b.add_argument("--cia", default="data/raw/cia_world_factbook_2022.json")
    b.add_argument("--out", default="data/processed/merged_health_2022.csv")
    b.set_defaults(func=cmd_build)

    a = sub.add_parser("analyze", help="Run basic analysis + correlation report")
    a.add_argument("--csv", default="data/processed/merged_health_2022.csv")
    a.add_argument("--report", default="reports/summary.md")
    a.add_argument("--heatmap", default="reports/correlation_heatmap.png")
    a.set_defaults(func=cmd_analyze)

    args = p.parse_args()
    return int(args.func(args))

if __name__ == "__main__":
    raise SystemExit(main())
