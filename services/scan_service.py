import asyncio
from datetime import datetime, timezone

from database import scan_history
from models.scan_result import ScanResult
from scanner.scan_worker import ScanWorker
from utils.validators import validate_ports, validate_target, validate_timeout


class ScanService:
    def __init__(self):
        self.worker = ScanWorker()
        self.stop_event: asyncio.Event | None = None

    async def run_scan(self, target, start_port, end_port, timeout, workers, progress_callback=None):
        target = validate_target(target)
        start_port, end_port = validate_ports(int(start_port), int(end_port))
        timeout = validate_timeout(float(timeout))
        result = ScanResult.create(target, start_port, end_port)
        self.stop_event = asyncio.Event()
        try:
            opened, closed, filtered = await self.worker.run(
                target, start_port, end_port, timeout, int(workers),
                self.stop_event, progress_callback
            )
            result.open_ports = [item.__dict__ for item in opened]
            result.closed_count = closed
            result.filtered_count = filtered
        except Exception as exc:
            result.error = str(exc)
        finally:
            result.finish()
            scan_history.add(result.to_dict())
            self.stop_event = None
        return result

    def stop(self):
        if self.stop_event:
            self.stop_event.set()
