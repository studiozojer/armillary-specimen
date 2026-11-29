"""Print the source files selected by an explicit specimen route."""

import argparse
from pathlib import Path
import tomllib


ROOT = Path(__file__).resolve().parent


def main():
    with (ROOT / "modules.toml").open("rb") as source:
        manifest = tomllib.load(source)
    operators = {op["name"]: op for op in manifest.get("operators", [])}
    protocols = manifest.get("protocols", [])
    on_demand = {p["name"]: p for p in protocols if p["load"] == "on-demand"}

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("summon", nargs="?", choices=["@" + name for name in operators])
    parser.add_argument("--protocol", choices=on_demand, help="Open this on-demand protocol.")
    args = parser.parse_args()

    selected = [p["source"] for p in protocols if p["load"] == "boot"]
    if args.summon:
        selected.extend(operators[args.summon[1:]]["boot"])
    if args.protocol:
        selected.append(on_demand[args.protocol]["source"])

    for path in selected:
        print(f"\n--- {path} ---")
        print((ROOT / path).read_text().rstrip())


if __name__ == "__main__":
    main()
