from collections import Counter
from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent.parent
IDEAS_FILE = BASE_DIR / "data" / "ideas.json"


def load_ideas():
    if not IDEAS_FILE.exists():
        return []
    return json.loads(IDEAS_FILE.read_text())


def summarize_by_strength(ideas):
    return Counter(idea.get("strength", "unknown") for idea in ideas)


def summarize_markets(ideas):
    return Counter(idea.get("market", "unspecified") for idea in ideas)


def main():
    ideas = load_ideas()
    if not ideas:
        print("No ideas yet. Add one with src/cli.py add")
        return
    print("Total ideas:", len(ideas))
    print("Strengths:")
    for strength, count in summarize_by_strength(ideas).items():
        print(f"  {strength}: {count}")
    top_markets = summarize_markets(ideas).most_common(4)
    print("Top markets:")
    for market, count in top_markets:
        print(f"  {market}: {count}")


if __name__ == "__main__":
    main()
