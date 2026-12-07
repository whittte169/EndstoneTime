# EndstoneTime

A lightweight player's playtime plugin for Minecraft Bedrock Edition servers running [Endstone](https://github.com/EndstoneMC/endstone).

## Features

- Automatic player registration on join.
- SQLite database for persistent statistics.
- Thread-safe database operations.
- Public `TimeAPI` for managing player playtime.
- /time command to show player's playtime

## Requirements

- Endstone `0.11.0` or newer
- Python 3.10+

## Installation

1. Download the latest release.
2. Place the plugin in your Endstone server's plugins directory.
3. Restart the server.

## API

The plugin provides `TimeAPI` with methods for managing player playtime:

| Method | Description |
|---|---|
| `get_player_hours(name)` | Get a player's playtime in hours |
| `get_player_minutes(name)` | Get a player's playtime in minutes |
| `get_player_seconds(name)` | Get a player's playtime in seconds |
| `get_player_milliseconds(name)` | Get a player's playtime in milliseconds |
| `add_player_hours(name, count)` | Add hours |
| `add_player_minutes(name, count)` | Add minutes |
| `add_player_seconds(name, count)` | Add seconds |
| `add_player_milliseconds(name, count)` | Add milliseconds |
| `remove_player_hours(name, count)` | Remove hours |
| `remove_player_minutes(name, count)` | Remove minutes |
| `remove_player_seconds(name, count)` | Remove seconds |
| `remove_player_milliseconds(name, count)` | Remove milliseconds |
| `register_player(name)` | Register a player |
| `unregister_player(name)` | Unregister a player |

## License

This project is licensed under the [MIT License](LICENSE).

Copyright (c) 2026 white
