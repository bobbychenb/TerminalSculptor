from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent.parent
IDEAS_FILE = BASE_DIR / "data" / "ideas.json"


def load_ideas():
    if not IDEAS_FILE.exists():
        return []
    return json.loads(IDEAS_FILE.read_text())


def format_idea(idea):
    lines = [f"### {idea['title']} ({idea['market']})", f"- Strength: {idea.get('strength', 'unknown')}"]
    notes = idea.get('notes')
    if notes:
        lines.append(f"- Notes: {notes}")
    return "\n".join(lines)


def main():
    ideas = load_ideas()
    if not ideas:
        print("No ideas recorded")
        return
    for idea in ideas:
        print(format_idea(idea))
        print()


if __name__ == "__main__":
    main()
