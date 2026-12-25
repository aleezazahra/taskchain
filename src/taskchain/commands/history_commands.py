import json
import typer

from pathlib import Path
from rich.console import Console
from rich.table import Table

from taskchain.core.events import get_all_events, get_task_events
app = typer.Typer()
console = Console()


@app.command()
def history(task_id: str = ""):
    events = (
        get_task_events(task_id)
        if task_id
        else get_all_events()
    )
    table = Table(title="TaskChain Event History")
    table.add_column("Event")
    table.add_column("Task ID")
    table.add_column("Type")
 
    table.add_column("Date")

    for event in events:
        table.add_row(
            event["id"][:8],
            event["task_id"][:8],
            event["event_type"],
            event["created_at"]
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

    console.print(f"Exported {len(events)} events to {output}")