import argparse
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List

BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_FILE = BASE_DIR / "config" / "signalforge.yml"
IDEAS_FILE = BASE_DIR / "data" / "ideas.json"


def ensure_state() -> None:
    """Create directories and files that mimic a lightweight workspace."""
    IDEAS_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not IDEAS_FILE.exists():
        IDEAS_FILE.write_text("[]\n")


def load_config() -> Dict[str, str]:
    """Work around a simple default config so CLI commands have a placeholder context."""
    if not CONFIG_FILE.exists():
        return {"side_focus": "alternatives", "alert_threshold": "medium"}
    content = CONFIG_FILE.read_text()
    pairs = [line.strip() for line in content.splitlines() if line.strip() and ":" in line]
    return {line.split(":", 1)[0].strip(): line.split(":", 1)[1].strip() for line in pairs}


def load_ideas() -> List[Dict]:
    """Read the idea dump that the CLI manipulates."""
    ensure_state()
    return json.loads(IDEAS_FILE.read_text())


def save_ideas(ideas: List[Dict]) -> None:
    """Persist updated ideas so later sessions can continue."""
    IDEAS_FILE.write_text(json.dumps(ideas, indent=2))


def add_entry(args: argparse.Namespace) -> None:
    """Capture a quick idea riff and save it."""
    ideas = load_ideas()
    entry = {
        "title": args.title,
        "market": args.market,
        "strength": args.strength,
        "notes": args.notes or "",
        "created_at": datetime.utcnow().isoformat() + "Z",
    }
    ideas.append(entry)
    save_ideas(ideas)
    print("Logged idea:", entry["title"])


def list_entries(_: argparse.Namespace) -> None:
    """Show idea titles so the backlog feels tangible."""
    ideas = load_ideas()
    if not ideas:
        print("No ideas recorded yet.")
        return
    for idea in ideas:
        print("-", idea["title"], f"({idea['market']}, strength {idea['strength']})")


def show_config(_: argparse.Namespace) -> None:
    """Display the current watcher context loaded from config."""
    cfg = load_config()
    print("Loaded context:")
    for key, value in cfg.items():
        print(f"  {key}: {value}")


def make_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser("signalforge", description="Triage and record quick entry ideas.")
    subparsers = parser.add_subparsers(dest="command")

    add_parser = subparsers.add_parser("add", help="Register a new market entry idea.")
    add_parser.add_argument("--title", required=True)
    add_parser.add_argument("--market", required=True)
    add_parser.add_argument("--strength", choices=["low", "medium", "high"], default="medium")
    add_parser.add_argument("--notes", help="Optional context or follow-up tasks.")

    subparsers.add_parser("list", help="List all stored ideas.")
    subparsers.add_parser("config", help="Show how configuration is currently interpreted.")
    parser.set_defaults(func=lambda _: parser.print_help())
    return parser


def main() -> None:
    args = make_parser().parse_args()
    if not hasattr(args, "func"):
        raise SystemExit("No command selected.")
    if callable(args.func):
        args.func(args)


if __name__ == "__main__":
    main()
