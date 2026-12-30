import asyncio
import socket
from collections.abc import Callable

from models.scan_result import PortResult
from scanner.host_detector import resolve_target
from utils.constants import COMMON_SERVICES, DEFAULT_TIMEOUT, DEFAULT_WORKERS, MAX_WORKERS


class PortScanner:
    async def scan(
        self,
        target: str,
        start_port: int,
        end_port: int,
        timeout: float = DEFAULT_TIMEOUT,
        workers: int = DEFAULT_WORKERS,
        stop_event: asyncio.Event | None = None,
        on_progress: Callable[[int, int], None] | None = None,
    ) -> tuple[list[PortResult], int, int]:
        address, family = resolve_target(target)
        ports = iter(range(start_port, end_port + 1))
        total = end_port - start_port + 1
        completed = 0
        open_ports: list[PortResult] = []
        closed_count = 0
        filtered_count = 0
        lock = asyncio.Lock()
        worker_count = max(1, min(workers, MAX_WORKERS, total))

        async def check_port(port: int):
            nonlocal completed, closed_count, filtered_count
            if stop_event and stop_event.is_set():
                return
            writer = None
            status = "closed"
            try:
                if family == socket.AF_INET6:
                    reader, writer = await asyncio.wait_for(
                        asyncio.open_connection(address, port, family=socket.AF_INET6),
                        timeout=timeout,
                    )
                else:
                    reader, writer = await asyncio.wait_for(
                        asyncio.open_connection(address, port, family=socket.AF_INET),
                        timeout=timeout,
                    )
                status = "open"
                writer.close()
                try:
                    await writer.wait_closed()
                except Exception:
                    pass
            except asyncio.TimeoutError:
                status = "filtered"
            except (ConnectionRefusedError, OSError):
                status = "closed"
            finally:
                if writer:
                    writer.close()
                async with lock:
                    completed += 1
                    if status == "open":
                        open_ports.append(PortResult(port, status, COMMON_SERVICES.get(port, "unknown")))
                    elif status == "filtered":
                        filtered_count += 1
                    else:
                        closed_count += 1
                    if on_progress:
                        on_progress(completed, total)

        async def worker():
            while not (stop_event and stop_event.is_set()):
                try:
                    port = next(ports)
                except StopIteration:
                    return
                await check_port(port)

        await asyncio.gather(*(worker() for _ in range(worker_count)))
        open_ports.sort(key=lambda item: item.port)
        return open_ports, closed_count, filtered_count
