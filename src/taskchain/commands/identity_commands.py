import json
import typer

from pathlib import Path
from rich.console import Console
from rich.table import Table

from taskchain.identity.manager import (
    get_identity,
    register_device
)

from taskchain.storage.database import get_connection


app = typer.Typer()
console = Console()


@app.command()
def show():
    identity = register_device()

    console.print(f"Device ID: {identity['id']}")
    console.print(f"Public key:\n{identity['public_key']}")


@app.command("export-public")
def export_public(
    output: Path = Path("taskchain-public-key.pem")
):
    identity = register_device()

    output.write_text(
        identity["public_key"],
        encoding="utf-8"
    )

    console.print(f"Public key exported to {output}")


@app.command()
def devices():
    connection = get_connection()

    try:
        rows = connection.execute(
            "SELECT * FROM devices"
        ).fetchall()

        table = Table(title="Registered Devices")

        table.add_column("Device ID")
        table.add_column("Name")
        table.add_column("Created")

        for device in rows:
            table.add_row(
                device["id"],
                device["name"],
                device["created_at"]
            )

        console.print(table)

    finally:
        connection.close()


@app.command()
def rename(name: str):
    identity = get_identity()
    register_device(name)

    console.print(f"Device renamed to {name}")