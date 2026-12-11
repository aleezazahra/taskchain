import typer 
from taskchain.storage.databse import initialize_databse

app=typer.Typer(
    name="taskchain",
    help="A decentralized to do app :))".
    no_args_is_help=True,
)

@app.callback()
def startup():
    initialize_databse()

@app.command()
def version():
    """display task version"""
    typer.echo("Taskchain v.1.0")

if __name__="__main__":
    app()
