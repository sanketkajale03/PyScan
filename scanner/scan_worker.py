import asyncio
from scanner.port_scanner import PortScanner


class ScanWorker:
    """Small orchestration wrapper; the GUI owns cancellation and progress UI."""

    def __init__(self):
        self.scanner = PortScanner()

    async def run(self, *args, **kwargs):
        return await self.scanner.scan(*args, **kwargs)
