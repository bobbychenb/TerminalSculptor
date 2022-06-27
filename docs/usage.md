# SignalForge CLI usage notes

### Starting a session
1. Use `python src/cli.py add --title "Retail GPT" --market retail --strength high` when a new idea pops up.
2. The `add` command prints the assigned `id`. Copy or glance at it if you need to link to the idea later.
3. Run `python src/cli.py list` to see how many ideas are lining up along with their `id` tags.
4. If I need to revisit a note, `python src/cli.py show --id <id>` prints the full entry and timestamp.
5. Keep `config` handy to remember which alert window and focus area are active before logging more notes.

### Periodic checks
- Launch `python scripts/idea_report.py` every few days to see which strengths/markets dominate the backlog.
- If a market starts to repeat, jot a reminder in `docs/notes.md` or adjust `config/signalforge.yml` manually to highlight that window.

This doc doubles as a quick reference when I open the repo from another machine or come back after a break.
