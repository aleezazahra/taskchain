import json
import uuid

from datetime import datetime, timezone

from taskchain.storage.database import get_connection
from taskchain.identity.manager import (
    get_identity,
    sign_data,
    verify_signature
)


def create_event(task_id, event_type, payload):
    identity = get_identity()

    event = {
        "id": str(uuid.uuid4()),
        "task_id": task_id,
        "event_type": event_type,
        "payload": payload,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "device_id": identity["id"],
        "public_key": identity["public_key"]
    }

    signed_data = json.dumps(
        event,
        sort_keys=True,
        separators=(",", ":")
    )

    event["signature"] = sign_data(signed_data)

    return event


def save_event(event):
    connection = get_connection()

    try:
        connection.execute("""
            INSERT OR IGNORE INTO events
            (id, task_id, event_type, payload,
             created_at, device_id, public_key, signature)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            event["id"],
            event["task_id"],
            event["event_type"],
            json.dumps(event["payload"]),
            event["created_at"],
            event["device_id"],
            event["public_key"],
            event["signature"]
        ))

        connection.commit()

    finally:
        connection.close()


def verify_event(event):
    signed_data = {
        "id": event["id"],
        "task_id": event["task_id"],
        "event_type": event["event_type"],
        "payload": event["payload"],
        "created_at": event["created_at"],
        "device_id": event["device_id"],
        "public_key": event["public_key"]
    }

    message = json.dumps(
        signed_data,
        sort_keys=True,
        separators=(",", ":")
    )

    return verify_signature(
        message,
        event["signature"],
        event["public_key"]
    )


def get_all_events():
    connection = get_connection()

    try:
        rows = connection.execute("""
            SELECT * FROM events ORDER BY created_at ASC, id ASC
        """).fetchall()

        events = []

        for row in rows:
            event = dict(row)
            event["payload"] = json.loads(event["payload"])
            events.append(event)

        return events

    finally:
        connection.close()


def get_task_events(task_id):
    return [
        event for event in get_all_events()
        if event["task_id"] == task_id
    ]


def import_event(event):
    if not verify_event(event):
        raise ValueError("Invalid event signature")

    save_event(event)