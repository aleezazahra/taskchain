import hashlib

from datetime import datetime,timezone
from platformdirs import user_data_path

from cryptography.hazmat.primitives.asymmetric.ed25519 import(
    Ed25519PrivateKey
)

from cryptography.hazmat.primitives import serialization
from taskchain.storage.database import get_connection

IDENTITY_DIR=user_data_path("taskchain")/"identity"

PRIVATE_KEY_PATH=IDENTITY_DIR/"private.pem"
PUBLIC_KEY_PATH=IDENTITY_DIR/'public.pem'

def generate_identity():
    IDENTITY_DIR.mkdir(parents=True,exist_ok=True)

    if PRIVATE_KEY_PATH.exists():
        return get_identity()

    private_key=Ed25519PrivateKey.generate()

    private_bytes=private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )
    public_bytes=private_key.public_key().public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )
    PRIVATE_KEY_PATH.write_bytes(private_bytes)
    PUBLIC_KEY_PATH.write_bytes(public_bytes)


    
    try:
        PRIVATE_KEY_PATH.chmod(0o600)

    except OSError:
        pass

    return get_identity()


def get_identity():
    if not PRIVATE_KEY_PATH.exists():
        return generate_identity()

    private_key=serialization.load_pem_private_key(
        PRIVATE_KEY_PATH.read_bytes(),
        password=None
    )

    public_key=private_key.public_key()

    public_bytes=public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )

    device_id=hashlib.sha256(public_bytes).hexdigest()[:32]

    return{
        "id":device_id,
        "private_key":private_key,
        "public_key":public_bytes.decode()
    }

def register_device(name="this device"):
    identity=get_identity()
    connection=get_connection()
    try:
        connection.execute("""
                INSERT OR REPLACE INTO DEVICES 
                (id,name,public_key,created_at)
                VALUES(?,?,?,?)

""",(
    identity["id"],
    name,
    identity["public_key"],
    datetime.now(timezone.utc).isoformat()

))
        connection.commit()

    finally:
        connection.close()


    return identity

def sign_data(data):
    identity=get_identity()
    signature=identity["private_key"].sign(
        data.encode()
    )
    return signature.hex()

def verify_signature(data,signature,public_key):
    try:
        key=serialization.load_pem_public_key(
            public_key.encode()
        )

        key.verify(
            bytes.fromhex(signature),
            data.encode()
        )

        return True

    except Exception:
        return False
