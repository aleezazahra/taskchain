
import json
import typer

from pathlib import Path

from taskchain.cli.ui import console, bunny_table, success
from taskchain.core.events import get_all_events, get_task_events

app = typer.Typer()


@app.command()
def history(task_id: str = ""):
    events = (
        get_task_events(task_id)
        if task_id
        else get_all_events()
    )

    table = bunny_table(
        "Your event history",
        ["Event", "Task ID", "Type", "Date"],
    )

    for event in events:
        table.add_row(
            event["id"][:8],
            event["task_id"][:8],
            event["event_type"],
            event["created_at"],
        )

    console.print(table)


@app.command()
def export(
    output: Path = Path("taskchain-export.json")
):
    events = get_all_events()

    output.write_text(
        json.dumps(events, indent=4),
        encoding="utf-8"
    )

    success(f"Exported {len(events)} events to {output}")
