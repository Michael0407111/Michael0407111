"""Compare answer accuracy and output format on hand-written examples."""
import json
import re

EXPECTED = {"toy-add": 7, "toy-count": 3}
OUTPUTS = [
    ("toy-add", "direct", "Answer: 7", False),
    ("toy-add", "format-example", "7", False),
    ("toy-count", "direct", "3", False),
    ("toy-count", "format-example", "I will count the", True),
]


def evaluate(text, expected):
    match = re.fullmatch(r"(?:Answer:\s*)?(-?\d+)", text.strip())
    content_ok = match is not None and int(match[1]) == expected
    format_ok = re.fullmatch(r"-?\d+", text.strip()) is not None
    return {"content_ok": content_ok, "format_ok": format_ok}


def main():
    incomplete = {item for item, _, _, capped in OUTPUTS if capped}
    conditions = sorted({condition for _, condition, _, _ in OUTPUTS})
    common = set(EXPECTED).difference(incomplete)
    for condition in conditions:
        common.intersection_update(
            item for item, group, _, _ in OUTPUTS if group == condition
        )

    rows = []
    for item, condition, text, capped in OUTPUTS:
        scores = evaluate(text, EXPECTED[item]) if not capped else None
        rows.append({
            "item": item, "condition": condition, "output": text,
            "suspected_truncation": capped, "in_common_set": item in common,
            "scores": scores,
        })
    print(json.dumps({"common_items": sorted(common), "rows": rows}, indent=2))


if __name__ == "__main__":
    main()
