from dataclasses import dataclass
import hashlib
import json
from typing import Any


@dataclass(frozen=True)
class MeshLedgerEntry:
    seq: int
    prev_hash: str
    operation: str
    region_id: str
    payload_json: str
    entry_hash: str


def compute_mesh_hash(seq: int, prev_hash: str, operation: str, region_id: str, payload_json: str) -> str:
    canonical = f"{seq}|{prev_hash}|{operation}|{region_id}|{payload_json}".encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


class MeshAuditLedger:
    """Tamper-evident SHA-256 hash chain attesting every multi-region active/active evaluation."""

    def __init__(self) -> None:
        self._entries: list[MeshLedgerEntry] = []

    def append(self, operation: str, region_id: str, payload: dict[str, Any]) -> MeshLedgerEntry:
        seq = len(self._entries) + 1
        prev_hash = self._entries[-1].entry_hash if self._entries else "0" * 64
        payload_json = json.dumps(payload, sort_keys=True, separators=(",", ":"))
        entry_hash = compute_mesh_hash(seq, prev_hash, operation, region_id, payload_json)
        entry = MeshLedgerEntry(
            seq=seq,
            prev_hash=prev_hash,
            operation=operation,
            region_id=region_id,
            payload_json=payload_json,
            entry_hash=entry_hash,
        )
        self._entries.append(entry)
        return entry

    def verify(self) -> tuple[bool, str]:
        prev = "0" * 64
        for idx, entry in enumerate(self._entries, start=1):
            if entry.seq != idx:
                return False, f"sequence mismatch at position {idx}: got {entry.seq}"
            if entry.prev_hash != prev:
                return False, f"broken previous hash link at seq {entry.seq}"
            expected = compute_mesh_hash(
                entry.seq,
                entry.prev_hash,
                entry.operation,
                entry.region_id,
                entry.payload_json,
            )
            if expected != entry.entry_hash:
                return False, f"sha256 digest mismatch at seq {entry.seq} ({entry.region_id})"
            prev = entry.entry_hash
        return True, "ok"

    def head_hash(self) -> str:
        return self._entries[-1].entry_hash if self._entries else "0" * 64

    def entries(self) -> list[MeshLedgerEntry]:
        return list(self._entries)

    def to_report(self) -> dict[str, Any]:
        ok, msg = self.verify()
        return {
            "entry_count": len(self._entries),
            "chain_valid": ok,
            "status_message": msg,
            "head_hash": self.head_hash(),
            "entries": [
                {
                    "seq": e.seq,
                    "operation": e.operation,
                    "region_id": e.region_id,
                    "prev_hash": e.prev_hash,
                    "entry_hash": e.entry_hash,
                }
                for e in self._entries
            ],
        }
