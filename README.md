# SignalForge

SignalForge is a personal project for tracking market entry ideas with a lightweight command-line helper and desktop log sync. It blends journal entries, alert templates, and idea sketches so a lone developer can experiment with market tactics and recall context quickly.

## Goals
- Capture quick idea notes and relevant data scraps without leaving the terminal.
- Let me assign signal strength, tagged markets, and notes in a single entry.
- Provide configuration stubs for alerting/resurfacing entries later.
- Keep everything offline-ready so work can happen during short windows.

## CLI preview

The CLI operates inside `src/cli.py` and is modeled after tools I have used when sketching ideas. It exposes three commands:

- `add` — log a new idea with title, market, strength, and optional notes.
- `list` — dump the recorded backlog so I remember what to revisit.
- `config` — echo the current watcher phrase, threshold, and window so I can check context before journaling, and surface `notify_style` so I remember the cadence (digest vs instant).
- `show` — peek at a recorded idea with full context, including creation time and notes, using the short `id` that `list` prints.

All data lives under `data/ideas.json`, and there is an initial config file in `config/signalforge.yml`.

## Workflow sketch

When working on SignalForge I run `src/cli.py add` during spare moments, then follow up with `python scripts/idea_report.py` while commuting to assess which market stories are catching momentum. The `config` command keeps the alert threshold visible so I can stay consistent, and `show` lets me revisit a specific riff before writing new notes. I keep `docs/usage.md` updated as a quick reference when I need to remind myself of the command order.

## Next Steps
- Build the CLI scaffolding and configuration loader.
- Add idea entry serialization and local history file layout.
- Start logging commands/responses for future UX tweaks.
