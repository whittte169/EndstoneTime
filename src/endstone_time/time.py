from endstone import Player
from endstone.plugin import Plugin
from endstone.command import Command, CommandSender
from endstone.event import event_handler, PlayerJoinEvent
import sqlite3
import threading
from typing import Optional

class TimeAPI:
    def __init__(self, plugin: Plugin) -> None:
        self.plugin = plugin
        self.plugin.data_folder.mkdir(parents=True, exist_ok=True)
        self.lock = threading.RLock()
        try:
            self.connect: Optional[sqlite3.Connection] = sqlite3.connect(self.plugin.data_folder / "database.db")
            with self.lock:
                with self.connect:    
                    self.connect.execute("CREATE TABLE IF NOT EXISTS time (name TEXT PRIMARY KEY, millis REAL)")
        except Exception as e:
            self.plugin.logger.error(str(e))

    def close(self) -> None:
        if self.connect is None:
            return
        self.connect.close()

    def _is_player_registered(self, name: str) -> bool:
        if self.connect is None:
            return False
        try:
            with self.lock:
                with self.connect:
                    row = self.connect.execute("SELECT * FROM time WHERE name = ?", (name,)).fetchone()
                    return True if row is not None else False
        except Exception as e:
            self.plugin.logger.error(str(e))
            return False

    def get_player_hours(self, name: str) -> int:
        if self.connect is None or not self._is_player_registered(name):
            return 0
        try:
            with self.lock:
                with self.connect:
                    row = self.connect.execute("SELECT millis FROM time WHERE name = ?", (name,)).fetchone()
                    return row[0] / 3600000 if row is not None else 0
        except Exception as e:
            self.plugin.logger.error(str(e))
            return 0

    def get_player_minutes(self, name: str) -> int:
        if self.connect is None or not self._is_player_registered(name):
            return 0
        try:
            with self.lock:
                with self.connect:
                    row = self.connect.execute("SELECT millis FROM time WHERE name = ?", (name,)).fetchone()
                    return row[0] / 60000 if row is not None else 0
        except Exception as e:
            self.plugin.logger.error(str(e))
            return 0

    def get_player_seconds(self, name: str) -> int:
        if self.connect is None or not self._is_player_registered(name):
            return 0
        try:
            with self.lock:
                with self.connect:
                    row = self.connect.execute("SELECT millis FROM time WHERE name = ?", (name,)).fetchone()
                    return row[0] / 1000 if row is not None else 0
        except Exception as e:
            self.plugin.logger.error(str(e))
            return 0

    def get_player_milliseconds(self, name: str) -> int:
        if self.connect is None or not self._is_player_registered(name):
            return 0
        try:
            with self.lock:
                with self.connect:
                    row = self.connect.execute("SELECT millis FROM time WHERE name = ?", (name,)).fetchone()
                    return row[0] if row is not None else 0
        except Exception as e:
            self.plugin.logger.error(str(e))
            return 0

    def add_player_hours(self, name: str, count: int) -> None:
        if self.connect is None or not self._is_player_registered(name):
            return
        try:
            with self.lock:
                with self.connect:
                    self.connect.execute("UPDATE time SET millis = millis + ? * 3600000 WHERE name = ?", (count, name))
                    self.connect.commit()
        except Exception as e:
            self.plugin.logger.error(str(e))

    def remove_player_hours(self, name: str, count: int) -> None:
        if self.connect is None or not self._is_player_registered(name):
            return
        try:
            with self.lock:
                with self.connect:
                    self.connect.execute("UPDATE time SET millis = millis - ? * 3600000 WHERE name = ?", (count, name))
                    self.connect.commit()
        except Exception as e:
            self.plugin.logger.error(str(e))

    def add_player_minutes(self, name: str, count: int) -> None:
        if self.connect is None or not self._is_player_registered(name):
            return
        try:
            with self.lock:
                with self.connect:
                    self.connect.execute("UPDATE time SET millis = millis + ? * 60000 WHERE name = ?", (count, name))
                    self.connect.commit()
        except Exception as e:
            self.plugin.logger.error(str(e))

    def remove_player_minutes(self, name: str, count: int) -> None:
        if self.connect is None or not self._is_player_registered(name):
            return
        try:
            with self.lock:
                with self.connect:
                    self.connect.execute("UPDATE time SET millis = millis - ? * 60000 WHERE name = ?", (count, name))
                    self.connect.commit()
        except Exception as e:
            self.plugin.logger.error(str(e))

    def add_player_seconds(self, name: str, count: int) -> None:
        if self.connect is None or not self._is_player_registered(name):
            return
        try:
            with self.lock:
                with self.connect:
                    self.connect.execute("UPDATE time SET millis = millis + ? * 1000 WHERE name = ?", (count, name))
                    self.connect.commit()
        except Exception as e:
            self.plugin.logger.error(str(e))

    def remove_player_seconds(self, name: str, count: int) -> None:
        if self.connect is None or not self._is_player_registered(name):
            return
        try:
            with self.lock:
                with self.connect:
                    self.connect.execute("UPDATE time SET millis = millis - ? * 1000 WHERE name = ?", (count, name))
                    self.connect.commit()
        except Exception as e:
            self.plugin.logger.error(str(e))


    def add_player_milliseconds(self, name: str, count: int) -> None:
        if self.connect is None or not self._is_player_registered(name):
            return
        try:
            with self.lock:
                with self.connect:
                    self.connect.execute("UPDATE time SET millis = millis + ? WHERE name = ?", (count, name))
                    self.connect.commit()
        except Exception as e:
            self.plugin.logger.error(str(e))

    def remove_player_milliseconds(self, name: str, count: int) -> None:
        if self.connect is None or not self._is_player_registered(name):
            return
        try:
            with self.lock:
                with self.connect:
                    self.connect.execute("UPDATE time SET millis = millis - ? WHERE name = ?", (count, name))
                    self.connect.commit()
        except Exception as e:
            self.plugin.logger.error(str(e))

    def register_player(self, name: str) -> None:
        if self.connect is None or self._is_player_registered(name):
            return
        try:
            with self.lock:
                with self.connect:
                    self.connect.execute("INSERT OR IGNORE INTO time (name, millis) VALUES (?, ?)", (name, 0))
                    self.connect.commit()
        except Exception as e:
            self.plugin.logger.error(str(e))

    def unregister_player(self, name: str) -> None:
        if self.connect is None or not self._is_player_registered(name):
            return
        try:
            with self.lock:
                with self.connect:
                    self.connect.execute("DELETE FROM time WHERE name = ?", (name,))
                    self.connect.commit()
        except Exception as e:
            self.plugin.logger.error(str(e))

class Time(Plugin):
    api_version = "0.11"
    prefix = "Time"

    commands = {
        "playtime": {
            "description": "Show my playtime",
            "usages": ["/playtime"],
            "permissions": ["endstone_time.usage"],
            "aliases": ["myplaytime"]
        }
    }

    permissions = {
        "endstone_time.usage": {
            "description": "Allows to use a /time command",
            "default": True
        }
    }

    def on_enable(self) -> None:
        self.logger.info("Player's playtime Plugin has loaded!")
        self.register_events(self)
        self.api = TimeAPI(self)
        self.server.scheduler.run_task(self, self.run_time, 0, 20)

    def on_disable(self) -> None:
        self.api.close()

    @event_handler
    def on_join(self, event: PlayerJoinEvent) -> None:
        self.api.register_player(event.player.name)

    def run_time(self) -> None:
        for player in self.server.online_players:
            self.api.add_player_seconds(player.name, 1)

    def on_command(self, sender: CommandSender, command: Command, args: list[str]) -> bool:
        if command.name == "playtime":
            if not isinstance(sender, Player):
                sender.send_error_message("Only players can use this command!")
                return False
            player_hours = self.api.get_player_hours(sender.name)
            player_minutes = self.api.get_player_minutes(sender.name)
            player_seconds = self.api.get_player_seconds(sender.name)
            is_registered = player_hours is not None and player_minutes is not None and player_seconds is not None
            if not is_registered:
                sender.send_error_message("Error! You're not registered in database!")
                return False
            sender.send_message(f"You're playtime: {str(round(player_hours)) if round(player_hours) > 0 else str(0)}h {str(round(player_minutes)) if round(player_minutes) > 0 else str(0)}m {str(round(player_seconds))}s")
            return True
        return False