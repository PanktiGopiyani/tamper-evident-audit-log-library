
import hashlib
import json
from dataclasses import dataclass


@dataclass
class AuditEntry:
    sequence: int
    record_id: str
    changes: list
    previous_hash: str
    entry_hash: str


class AuditLog:
    def __init__(self):
        self.entries = []

    def _calculate_hash(self, sequence, record_id, changes, previous_hash):
        data = {
            "sequence": sequence,
            "record_id": record_id,
            "changes": changes,
            "previous_hash": previous_hash
        }

        encoded_data = json.dumps(
            data, sort_keys=True, separators=(",", ":")
        ).encode("utf-8")

        return hashlib.sha256(encoded_data).hexdigest()

    def add_entry(self, record_id, changes):
        previous_hash = (
            self.entries[-1].entry_hash
            if self.entries else "0" * 64
        )

        sequence = len(self.entries) + 1

        entry_hash = self._calculate_hash(
            sequence, record_id, changes, previous_hash
        )

        entry = AuditEntry(
            sequence,
            record_id,
            changes,
            previous_hash,
            entry_hash
        )

        self.entries.append(entry)
        return entry

    def verify(self):
        previous_hash = "0" * 64

        for index, entry in enumerate(self.entries, start=1):
            if entry.sequence != index:
                return False

            if entry.previous_hash != previous_hash:
                return False

            expected_hash = self._calculate_hash(
                entry.sequence,
                entry.record_id,
                entry.changes,
                entry.previous_hash
            )

            if entry.entry_hash != expected_hash:
                return False

            previous_hash = entry.entry_hash

        return True
