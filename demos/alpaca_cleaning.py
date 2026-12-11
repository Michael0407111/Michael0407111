"""Write messages JSONL and a reason log from synthetic instruction records."""
import argparse
import json
from pathlib import Path

SAMPLES = [
    ("Give a shape", "", "Circle"),
    ("Translate this", "Good morning", "Buenos días"),
    ("Give a shape", "", "Circle"),
    ("Name a color", "", ""),
    ("List words", "", " ".join(["word"] * 30)),
    ("Give a season", "", "Spring"),
]


def clean(samples, word_limit):
    seen = set()
    retained, log = [], []
    for index, (instruction, context, answer) in enumerate(samples, start=1):
        instruction, context, answer = (field.strip() for field in (
            instruction, context, answer
        ))
        user = "\n\n".join(filter(None, (instruction, context)))
        pair = (user, answer)
        reason = None
        if not instruction or not answer:
            reason = "missing_content"
        elif pair in seen:
            reason = "duplicate"
        elif len(user.split()) + len(answer.split()) > word_limit:
            reason = "over_length"
        else:
            seen.add(pair)
            retained.append({"messages": [
                {"role": "user", "content": user},
                {"role": "assistant", "content": answer},
            ]})
        if reason:
            log.append({"source_row": index, "reason": reason})
    return retained, log


def write_jsonl(path, rows):
    with path.open("w", encoding="utf-8") as output:
        for row in rows:
            output.write(json.dumps(row, ensure_ascii=False) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Directory for demo outputs")
    args = parser.parse_args()
    samples, rejected = clean(SAMPLES, word_limit=12)
    print(json.dumps({"kept": len(samples), "removed": len(rejected),
                      "log": rejected}, indent=2))
    if args.output is not None:
        args.output.mkdir(parents=True, exist_ok=True)
        write_jsonl(args.output / "clean.messages.jsonl", samples)
        write_jsonl(args.output / "cleaning-log.jsonl", rejected)


if __name__ == "__main__":
    main()
