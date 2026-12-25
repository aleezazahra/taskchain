import typer
import sys

from taskchain.storage.database import initialize_database
from taskchain.identity.manager import register_device
from taskchain.cli.ui import show_banner

from taskchain.cli.commands import (
    task_commands,
    history_commands,
    identity_commands,
    network_commands
)

app = typer.Typer(
    name="taskchain",
    help="Your tasks. Your devices. One history.\n\nA local-first, peer-to-peer task manager.",
    rich_markup_mode="rich",
)


def main():
    """Launch Taskchain with branding even when Typer exits for --help."""
    if "--help" in sys.argv[1:]:
        show_banner()
    app()

app.add_typer(task_commands.app, name="task")
app.add_typer(history_commands.app, name="history")
app.add_typer(identity_commands.app, name="identity")
app.add_typer(network_commands.app, name="node")


@app.callback()
def startup():
    initialize_database()
    register_device()
    show_banner()


if __name__ == "__main__":
    main()
