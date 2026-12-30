from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from uuid import uuid4


@dataclass
class PortResult:
    port: int
    status: str
    service: str = "unknown"


@dataclass
class ScanResult:
    target: str
    start_port: int
    end_port: int
    started_at: str
    finished_at: str = ""
    scan_id: str = field(default_factory=lambda: str(uuid4()))
    open_ports: list[dict] = field(default_factory=list)
    closed_count: int = 0
    filtered_count: int = 0
    error: str = ""

    @classmethod
    def create(cls, target: str, start_port: int, end_port: int):
        return cls(
            target=target,
            start_port=start_port,
            end_port=end_port,
            started_at=datetime.now(timezone.utc).isoformat(timespec="seconds"),
        )

    def finish(self):
        self.finished_at = datetime.now(timezone.utc).isoformat(timespec="seconds")

    def to_dict(self):
        return asdict(self)
