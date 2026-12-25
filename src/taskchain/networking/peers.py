from datetime import datetime,timezone

from taskchain.storage.database import get_connection

def add_peer(peer_id,name,address):
    connection=get_connection()

    try:
        connection.execute("""
            INSERT OR REPLACE INTO peers
            (id,name,address,added_at)
            VALUES(?,?,?,?)

""",(
    peer_id,
    name,
    address,
    datetime.now(timezone.utc).isoformat()

))
        connection.commit()
    finally:
        connection.close()

def list_peers():
    connection=get_connection()

    try:
        rows=connection.execute(
            "SELECT * FROM peers"
        ).fetchall()

        return [dict(row) for row in rows]

    finally:
        connection.close()

def remove_peer(peer_id):
    connection=get_connection()
    try:
        connection.execute(
            "DELETE FROM peers WHERE id=?",
            (peer_id,)
        )

        connection.commit()

    finally:
        connection.close()

