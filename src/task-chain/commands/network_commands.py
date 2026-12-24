import asyncio
import typer 


from rich.console import Console
from networking.node import start_server
from networking.sync import sync_all

from networking.peers import add_peer,list_peers

app=typer.Typer()
console=Console()

@app.command()

def start(
    host:str="0.0.0.0",
    port:int=8765
):
    asyncio.run(start_server(host,port))


@app.command*()

def pair(
    address:str,
    name:str="Unknowd device"
):
    async def connect():
        from networking.sync import request

        response=await request(
            address,
            "hello"
        )

        add_peer(
            response["id"],
            name,
            address
        )

        console.print(
            f"Paired with {name}:{response['id']}"
        )

        asyncio.run(connect())

@app.command()
def peers():
    for peer in list_peers():
        console.print(
            f"{peer['name']} | {peer['address']} | {peer['id']}"
        )


@app.command()
def sync():
    asyncio.run(sync_all())
