"""Schreibt erfundene Zustände der letzten 24 Stunden in die Datenbank der Vorschau-Instanz.

Aufruf (Home Assistant muss gestoppt sein): python seed_history.py <Arbeitsordner>
"""

import math
import sqlite3
import sys
import time
from pathlib import Path


def values(entity_id: str, step: int) -> str:
    wave = math.sin(step / 96 * 2 * math.pi - 2)
    match entity_id:
        case "sensor.outside_temperature":
            return f"{9 + 5.5 * wave + 0.4 * math.sin(step / 2):.1f}"
        case "sensor.outside_humidity":
            return f"{56 - 13 * wave + 1.5 * math.sin(step / 3):.0f}"
        case "lock.front_door":
            return "unlocked" if step in (30, 31, 62, 63, 64, 80) else "locked"
        case _:
            return "on" if 70 <= step <= 88 or 24 <= step <= 30 else "off"


def main() -> None:
    database = Path(sys.argv[1]) / "config" / "home-assistant_v2.db"
    entities = ("sensor.outside_temperature", "sensor.outside_humidity", "lock.front_door", "switch.ac")
    now = time.time()
    with sqlite3.connect(database) as db:
        for entity_id in entities:
            query = (
                "SELECT m.metadata_id, MIN(s.last_updated_ts), s.attributes_id FROM states_meta m "
                "JOIN states s ON s.metadata_id = m.metadata_id WHERE m.entity_id = ?"
            )
            meta, oldest, attributes = db.execute(query, (entity_id,)).fetchone()
            rows = []
            for step in range(96):
                stamp = now - (96 - step) * 900
                if stamp < oldest:
                    rows.append((meta, values(entity_id, step), stamp, attributes))
            db.executemany(
                "INSERT INTO states (metadata_id, state, last_updated_ts, attributes_id, origin_idx) "
                "VALUES (?, ?, ?, ?, 0)",
                rows,
            )
            print(entity_id, len(rows))
        db.execute("UPDATE recorder_runs SET start = datetime('now', '-2 days')")


if __name__ == "__main__":
    main()
