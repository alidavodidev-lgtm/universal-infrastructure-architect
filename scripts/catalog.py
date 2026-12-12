"""Query and validate the local infrastructure catalog or score supplied evidence."""

import argparse
import json
import math
from pathlib import Path
import re
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1] / "catalog"
RECORD_FILE = ROOT / "technologies.json"
ID_PATTERN = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def verify(catalog, index, compatibility, decisions):
    domains, records = catalog["domains"], catalog["records"]
    if any(document["version"] != 1 for document in (catalog, compatibility, decisions)):
        raise ValueError("Unsupported catalog version")
    if set(domains) != set(index):
        raise ValueError("Topic index domains do not match the catalog")
    if any(not ID_PATTERN.fullmatch(key) for key in (*domains, *records)):
        raise ValueError("Invalid domain or record ID")
    for domain, members in index.items():
        expected = {key for key, record in records.items() if record["domain"] == domain}
        if not expected or len(members) != len(expected) or set(members) != expected:
            raise ValueError(f"Incomplete or duplicated index for {domain}")
    for key, record in records.items():
        source = urlparse(record["source"])
        if record["domain"] not in domains or not record["name"] or not record["purpose"]:
            raise ValueError(f"Missing record metadata for {key}")
        if source.scheme != "https" or not source.hostname:
            raise ValueError(f"Invalid HTTPS source for {key}")
        if set(record.get("alternatives", ())) - records.keys():
            raise ValueError(f"Missing alternative record for {key}")
    for stack in compatibility["entries"]:
        parts = stack["parts"]
        if len(set(parts)) < 2 or len(parts) != len(set(parts)) or set(parts) - records.keys():
            raise ValueError(f"Invalid reference in {stack['use_case']}")
        if not stack["checks"]:
            raise ValueError(f"Missing compatibility checks for {stack['use_case']}")
    if not decisions["hard_constraints"] or not decisions["criteria"]:
        raise ValueError("Decision matrix must define constraints and scoring criteria")
    if any(type(weight) is not int or weight <= 0 for weight in decisions["criteria"].values()):
        raise ValueError("Default weights must be positive integers")
    return {"domains": len(domains), "records": len(records), "compatibility_scenarios": len(compatibility["entries"])}


def lookup(catalog, args):
    records = catalog["records"]
    if args.domain and args.domain not in catalog["domains"]:
        raise ValueError(f"Unknown domain {args.domain!r}. Run domains for valid IDs.")
    tokens = args.query.casefold().split()
    if not tokens and not args.domain:
        raise ValueError("Provide a query or a domain")
    results = []
    for key, record in records.items():
        if args.domain and record["domain"] != args.domain:
            continue
        names = f"{key} {record['name']}".casefold()
        searchable = f"{names} {record['domain']} {record['purpose'].casefold()}"
        if all(token in searchable for token in tokens):
            exact = args.query.casefold().strip() in (key, record["name"].casefold())
            rank = (not exact, not all(token in names for token in tokens), key)
            results.append((rank, {"id": key, **record}))
    results.sort(key=lambda result: result[0])
    return {"total_matches": len(results), "results": [item for _, item in results[:args.limit]]}


def numeric(value):
    return type(value) in (int, float) and 0 <= value <= 1_000_000 and math.isfinite(value)


def score(matrix, entry):
    gates = entry["hard_constraints"]
    if not isinstance(gates, dict) or set(gates) - set(matrix["hard_constraints"]):
        raise ValueError("Unknown hard constraint")
    for value in gates.values():
        if value not in ("pass", "fail", "unknown", "not_applicable"):
            raise ValueError("A hard constraint must be pass, fail, unknown, or not_applicable")
    blockers = [name for name in matrix["hard_constraints"] if gates.get(name, "unknown") not in ("pass", "not_applicable")]
    if blockers:
        state = "ineligible" if any(gates.get(name) == "fail" for name in blockers) else "unverified"
        return {"status": state, "blocking_constraints": blockers, "score_pct": None}

    defaults = matrix["criteria"]
    weights = entry.get("weights", defaults)
    ratings = entry["scores"]
    if not isinstance(weights, dict) or not weights or set(weights) - set(defaults):
        raise ValueError("Provide at least one valid scoring weight")
    if any(not numeric(weight) for weight in weights.values()) or not sum(weights.values()):
        raise ValueError("Weights must be finite, nonnegative and not all zero")
    if not isinstance(ratings, dict) or set(ratings) - set(weights):
        raise ValueError("Scores include a criterion without a weight")
    scale = max(matrix["scale"])
    if any(value is not None and (not numeric(value) or value > scale) for value in ratings.values()):
        raise ValueError(f"Scores must be null or between 0 and {scale}")
    rated = {key: value for key, value in ratings.items() if value is not None and weights[key]}
    covered = sum(weights[key] for key in rated)
    return {
        "status": "rated" if covered else "unrated",
        "score_pct": round(100 * sum(value * weights[key] for key, value in rated.items()) / (scale * covered), 2) if covered else None,
        "weighted_coverage_pct": round(100 * covered / sum(weights.values()), 2),
        "omitted_criteria": [key for key in weights if weights[key] and key not in rated],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("validate", help="Validate indexes, references, and the default decision matrix")
    commands.add_parser("domains", help="List domain IDs and titles")
    search = commands.add_parser("search", help="Return a bounded list of local catalog matches")
    search.add_argument("query", nargs="?", default="")
    search.add_argument("--domain")
    search.add_argument("--limit", type=int, choices=range(1, 26), default=8, metavar="1-25")
    info = commands.add_parser("show", help="Inspect a single technology record")
    info.add_argument("id")
    stack = commands.add_parser("compatibility", help="Find candidate integration patterns by record ID")
    stack.add_argument("ids", nargs="+")
    scoring = commands.add_parser("score", help="Check hard constraints and score ratings from JSON")
    scoring.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "score":
            result = score(read(ROOT / "decision-matrix.json"), read(args.input))
        else:
            catalog = read(RECORD_FILE)
            if args.command == "search":
                result = lookup(catalog, args)
            elif args.command == "show":
                result = catalog["records"][args.id]
            elif args.command == "domains":
                result = {key: value["title"] for key, value in catalog["domains"].items()}
            elif args.command == "compatibility":
                unknown = set(args.ids) - catalog["records"].keys()
                if unknown:
                    raise ValueError(f"Unknown records: {', '.join(sorted(unknown))}")
                result = [entry for entry in read(ROOT / "compatibility-matrix.json")["entries"] if set(args.ids) <= set(entry["parts"])]
            else:
                result = verify(catalog, read(ROOT / "technology-index.json"), read(ROOT / "compatibility-matrix.json"), read(ROOT / "decision-matrix.json"))
        print(json.dumps(result, indent=2, ensure_ascii=True))
    except (OSError, TypeError, KeyError, ValueError) as error:
        parser.exit(2, f"catalog: {error}\n")


if __name__ == "__main__":
    main()
