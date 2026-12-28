"""Offline completeness check for a human review. No deployment capability."""

import json
import sys
from pathlib import Path

GATES = (
    "topology",
    "scope",
    "data",
    "eval_first",
    "prompt",
    "iterate",
    "secure",
    "instrument",
    "canary",
)


def valid_text(x):
    return isinstance(x, str) and x.strip().casefold() not in {
        "",
        "unknown",
        "pending",
        "tbd",
        "n/a",
        "none",
        "unassigned",
        "-",
    }


def review(doc):
    if not isinstance(doc, dict) or set(doc) != {"candidate", "environment", "gates"}:
        raise ValueError("Expected candidate, environment and gates")
    if not valid_text(doc["candidate"]) or not valid_text(doc["environment"]):
        raise ValueError("Identify the candidate and environment")
    entries = doc["gates"]
    if not isinstance(entries, dict) or set(entries) != set(GATES):
        raise ValueError("Use the nine gate names from the reference record")
    blockers = []
    for key in GATES:
        row = entries[key]
        if not isinstance(row, dict) or set(row) != {
            "owner",
            "status",
            "evidence",
            "next_test",
        }:
            raise ValueError(f"Invalid fields for {key}")
        if row["status"] not in ("missing", "failed", "verified") or not all(
            isinstance(x, str) for x in row.values()
        ):
            raise ValueError(f"Invalid entry for {key}")
        if row["status"] != "verified" or not all(
            valid_text(row[k]) for k in ("owner", "evidence", "next_test")
        ):
            blockers.append(key)
    return {
        "recommendation": "HOLD" if blockers else "HUMAN_REVIEW",
        "blockers": blockers,
    }


def unique(items):
    obj = {}
    for k, v in items:
        if k in obj:
            raise ValueError("Repeated JSON key")
        obj[k] = v
    return obj


if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise ValueError("Supply one JSON record")
        result = review(
            json.loads(Path(sys.argv[1]).read_text(), object_pairs_hook=unique)
        )
    except (ValueError, OSError) as error:
        print(f"Invalid review record ({type(error).__name__})", file=sys.stderr)
        sys.exit(2)
    print(json.dumps(result, indent=2))
    sys.exit(int(bool(result["blockers"])))
