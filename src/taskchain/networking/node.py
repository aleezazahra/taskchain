import asyncio
import json

from taskchain.identity.manager import get_identity
from taskchain.core.events import get_all_events, import_event

async def handle_client(reader,writer):
    try:
        line=await asyncio.wait_for(
            reader.readline(),
            timeout=30
        )

        request=json.loads(line.decode())

        if request.get("action")=="hello":
            identity=get_identity()

            response={
                "id":identity["id"],
                "public_key":identity["public_key"]
            }

        elif request.get("action")=="get_events":
            response={
                "events":get_all_events()

            }
        elif request.get("action")=="push_events":
            accepted=0

            for event in request.get("events",[]):
                try:
                    import_event(event)
                    accepted+=1
                except(ValueError,KeyError,TypeError):
                    continue

            response={
                "accepted":accepted
            }

        else:
            response={
                "error":"Unknown action"
            }

        writer.write(
            (json.dumps(response)+"\n").encode()
        )

        await writer.drain()

    except Exception as error:
        print("connection error",error)

    finally:
        writer.close()
        await writer.wait_closed()

async def start_server(host="0.0.0.0",port=8765):
    server=await asyncio.start_server(
        handle_client,
        host,
        port,

    )

    print(f"Taskchain node listening on {host}:{port}")

    async with server:
            await server.serve_forever()
            
