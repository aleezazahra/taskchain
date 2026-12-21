import json
import hashlib

import uuid
import os

from datetime import datetime,timezone
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.table import Table

from platformdirs import user_data_path

app=typer.Typer(
    name='taskchain',
    help="A local-first decentralized task manager",
    no_args_is_help=True,
)

identity_app=typer.Typer(
    help="manage your technical device identity"
)

app.add_typer(identity_app,name="identity")

console=Console()

DATA_DIR=Path(user_data_path("taskchain"))
DB_PATH=DATA_DIR/"taskchain.db"
PRIVATE_KEY_PATH=DATA_DIR/"private.pem"
PUBLIC_KEY_PATH=DATA_DIR/"public.pem"
