import typer

from storage.database import initialize_database
from identity.manager import register_device


from commands import(
    task_commands,
    history_commands,
    identity_commands,
    network_commands
)

app=typer.Typer(
    name="taskchain",
    help="A local-first decentralized task manager"
)

app.add_typer(
    task_commands.app,
    name="task"
)

app.add_typer(
    history_commands.app,
    name="history"
)

app.add_typer(
    identity_commands.app,
    name="identity"
)

app.add_typer(
    network_commands.app,
    name="node"
)

@app.callback()

def startup():
    initialize_database()
    register_device()

if __name__=="__main__":
    app()