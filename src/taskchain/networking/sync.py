import asyncio
import json

from taskchain.networking.peers import list_peers
from taskchain.core.events import get_all_events, import_event


async def request(address, action, events=None):
    host, port = address.rsplit(":", 1)

    reader, writer = await asyncio.open_connection(
        host,
        int(port)
    )

    message = {
        "action": action
    }

    if events is not None:
        message["events"] = events

    writer.write(
        (json.dumps(message) + "\n").encode()
    )

    await writer.drain()

    response = await asyncio.wait_for(
        reader.readline(),
        timeout=30
    )

    writer.close()
    await writer.wait_closed()

    return json.loads(response.decode())


async def sync_peer(peer):
    remote_events = await request(
        peer["address"],
        "get_events"
    )

    imported = 0

    for event in remote_events.get("events", []):
        try:
            import_event(event)
            imported += 1
        except (ValueError, KeyError, TypeError):
            continue

    local_events = get_all_events()

    response = await request(
        peer["address"],
        "push_events",
        local_events
    )

    return {
        "imported": imported,
        "sent": response.get("accepted", 0)
    }


async def sync_all():
    peers = list_peers()

    for peer in peers:
        try:
            result = await sync_peer(peer)

            print(
                f"{peer['name']}: "
                f"received {result['imported']}, "
                f"sent {result['sent']}"
            )

        except Exception as error:
            print(f"Could not sync with {peer['name']}: {error}")





        