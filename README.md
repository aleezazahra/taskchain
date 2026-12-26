# Taskchain

A decentralized task management designed around peer-to-peer synchronization,It uses an event based approach to track task changes and allowing devices to maintain their own task history.

## Features

- Create and manages tasks easily through CLI
- Maintain a local database
- Register a device identity locally
- rename devices
- cryptographic signatures for authentication
- start a local networking node
- pair devices
- discover and inspect peers
- exchange task history without depending on a centralized server

## AI usage

Used codex to fix import, syntax, and file layout issues across the project
used codex to fix bunny image rendering on different terminals so it doesnt break

## Tech Stack

- Python
- typer : CLI framework
- Rich : terminal formatting and output
- SQLAlchemy : Database interations
- SQLite : local databse storage
- PYdantic : Data validation and structured models
- Cryptography
- Platformdirs
- asyncio : asynchronus networking
- uv : Dependency and project management
- pytest
- pytest-asyncio

## Screenshots
![alt text](image-2.png)
![alt text](image-3.png)

## Basic working

1. CLI callback initializes the local database and register devices.
2. Task operations are represented through evennts.
3. each device gets its own identity information.
4. Used asynchronus networking to communicate with other nodes.

## Installation

## Pypi

```
pip install taskchain-p2p
```

### Linux

1. Clone the Repository

   ```bash
   git clone https://github.com/aleezazahra/taskchain
   cd taskchain
   ```

2. Install uv if not already installed

   ```bash
   curl curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

   Restart your terminal

3. Install dependencies

   ```bash
   uv sync
   ```

4. Run Taskchain

   ```bash
   uv run taskchain --help
   ```

5. Optional : activate venv

   ```bash
   source ./venv/bin/activate
   ```

6. Execute taskchain

   ```bash
   taskchain --help
   ```

### Windows

1. Clone the repository

   ```powershell
   git clone https://github.com/aleezazahra/taskchain
   cd taskchain
   ```

2. Install uv

   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

   Restart powershell

3. Install dependencies

   ```bash
   uv sync
   ```

4. Run taskchain

   ```bash
   uv run taskchain --help
   ```

5. Activate the venv and run

   ```powershell
   .venv/Scripts/Activate.ps1
   ```

   ```bash
   taskchain --help
   ```

# CLI Usage

| Command | Description |
|---|---|
| `taskchain task` | Task management |
| `taskchain history` | Event history |
| `taskchain identity` | Device identity management |
| `taskchain node` | Networking and synchronization |

## General Help

Displaying all commands :

```bash
taskchain --help
```

Get help for an individual command group:

```bash
taskchain task --help
taskchain history --help
taskchain identity --help
taskchain node --help
```

## tasks

```bash
taskchain add "task-goes-here
```

```bash
taskchain task delete "task-id"
```

```bash
taskchain task list
```

```bash
taskchain task reopen
```

```bash
taskchain task delete "task-id"
```

```bash
taskchain task edit "task-id"
```

## Identity Management

```bash
taskchain identity show
```

View registered devices:

```bash
taskchain identity devices
```

Export public identity information:

```bash
taskchain identity export-public
```

Rename the current device:

```bash
taskchain identity rename --help
```

## Event History

```bash
taskchain history --help
```

### Start a node

```bash
taskchain node start --help
```

Check the available arguments before starting a node.

### Pair devices

```bash
taskchain node pair --help
```

Use the pairing command to establish a relationship with another device.

### View peers

```bash
taskchain node peers
```

### Synchronize events

```bash
taskchain node sync --help
```

Check the required arguments and options before initiating synchronization.