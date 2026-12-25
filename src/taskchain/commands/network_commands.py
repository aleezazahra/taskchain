import asyncio
import typer
from rich.console import Console
from taskchain.networking.node import start_server
from taskchain.networking.sync import request, sync_all
from taskchain.networking.peers import add_peer, list_peers

app = typer.Typer(); console = Console()
@app.command()
def start(host: str = "0.0.0.0", port: int = 8765): asyncio.run(start_server(host, port))
@app.command()
def pair(address: str, name: str = "Unknown device"):
    async def connect():
        response = await request(address, "hello")
        add_peer(response["id"], name, address)
        console.print(f"Paired with {name}: {response['id']}")
    asyncio.run(connect())
@app.command()
def peers():
    for peer in list_peers(): console.print(f"{peer['name']} | {peer['address']} | {peer['id']}")
@app.command()
def sync(): asyncio.run(sync_all())
