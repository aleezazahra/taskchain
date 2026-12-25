import uuid




from datetime import datetime, timezone
from taskchain.storage.database import get_connection
from taskchain.core.events import create_event, save_event, get_all_events
def now():
    return datetime.now(timezone.utc).isoformat()


def apply_event(connection, event):
    task_id = event["task_id"]
    event_type = event["event_type"]
    payload = event["payload"]

    if event_type == "TASK_CREATED":
        connection.execute("""
            INSERT OR IGNORE INTO tasks
            (id, title, description, priority, completed,
             created_at, updated_at, device_id)
            VALUES (?, ?, ?, ?, 0, ?, ?, ?)
        """, (
            task_id,
            payload["title"],
            payload["description"],
            payload["priority"],
            event["created_at"],
            event["created_at"],
            event["device_id"]
        ))

    elif event_type == "TASK_EDITED":
        connection.execute("""
            UPDATE tasks
            SET title = ?, description = ?,
                priority = ?, updated_at = ?
            WHERE id = ?
        """, (
            payload["title"],
            payload["description"],
            payload["priority"],
            event["created_at"],
            task_id
        ))

    elif event_type == "TASK_COMPLETED":
        connection.execute("""
            UPDATE tasks SET completed = 1, updated_at = ?
            WHERE id = ?
        """,
          (event["created_at"], task_id))

    elif event_type == "TASK_UNCOMPLETED":
        connection.execute("""
            UPDATE tasks
            SET completed = 0, updated_at = ?
            WHERE id = ?
        """,
          (event["created_at"], task_id))

    elif event_type == "TASK_DELETED":
        connection.execute("""
            DELETE FROM tasks WHERE id = ?
        """, 
        (task_id,))


def record_event(event):
    connection = get_connection()

    try:
        connection.execute("BEGIN IMMEDIATE")

        existing = connection.execute(
            "SELECT 1 FROM events WHERE id = ?",
            (event["id"],)
        ).fetchone()

        if existing:
            connection.rollback()
            return

        connection.execute("""
            INSERT INTO events
            (id, task_id, event_type, payload,
             created_at, device_id, public_key, signature)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            event["id"],
            event["task_id"],
 event["event_type"],
            __import__("json").dumps(event["payload"]),
            event["created_at"],
            event["device_id"],
            event["public_key"],

            event["signature"]
        ))

        apply_event(connection, event)

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def add_task(title, description="", priority="medium"):
    task_id = str(uuid.uuid4())

    event = create_event(
        task_id,
        "TASK_CREATED",
        {
            "title": title,
            "description": description,
            "priority": priority
        }
    )

    record_event(event)

    return task_id


def list_tasks():
    connection = get_connection()

    try:
        rows = connection.execute("""
            SELECT * FROM tasks ORDER BY created_at DESC
        """).fetchall()

        return [dict(row) for row in rows]

    finally:
        connection.close()


def get_task(task_id):
    connection = get_connection()

    try:
        row = connection.execute("""
            SELECT * FROM tasks WHERE id = ?
        """, (task_id,)).fetchone()

        return dict(row) if row else None

    finally:
        connection.close()


def edit_task(task_id, title, description, priority):
    if not get_task(task_id):
        raise ValueError("Task not found")

    event = create_event(
        task_id,
        "TASK_EDITED",
        {
            "title": title,
            "description": description,
            "priority": priority
        }
    )

    record_event(event)


def complete_task(task_id):
    task = get_task(task_id)

    if not task:
        raise ValueError("Task not found")

    event = create_event(
        task_id,
        "TASK_COMPLETED",
        {}
    )

    record_event(event)


def uncomplete_task(task_id):
    task = get_task(task_id)

    if not task:
        raise ValueError("Task not found")

    event = create_event(
        task_id,
        "TASK_UNCOMPLETED",
        {}
    )

    record_event(event)


def delete_task(task_id):
    if not get_task(task_id):
        raise ValueError("Task not found")

    event = create_event(
        task_id,
        "TASK_DELETED",
        {}
    )

    record_event(event)


def rebuild_tasks():
    connection = get_connection()

    try:
        connection.execute("DELETE FROM tasks")

        events = get_all_events()

        for event in events:
            apply_event(connection, event)

        connection.commit()
        

    finally:
        connection.close()